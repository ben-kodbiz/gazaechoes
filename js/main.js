async function loadStories(){
  const resp = await fetch('stories01.json');
  const data = await resp.json();
  // If the data is in the format { stories: [...] }, return the stories array
  // If the data is directly an array, return it as is
  return Array.isArray(data) ? data : (data.stories || []);
}

function mkCard(story){
  const tpl = document.getElementById('cardTpl');
  const node = tpl.content.cloneNode(true);
  node.querySelector('.thumb').src = story.thumbnail || 'images/placeholder.jpg';
  node.querySelector('.thumb').alt = story.title;
  node.querySelector('.title').textContent = story.title;
  node.querySelector('.summary').textContent = story.summary;
  node.querySelector('.date').textContent = story.date;
  node.querySelector('.location').textContent = story.location;
  node.querySelector('.open').addEventListener('click', ()=> openModal(story));
  return node;
}

function renderGrid(stories){
  const grid = document.getElementById('grid');
  grid.innerHTML='';
  if(stories.length===0){
    grid.innerHTML='<p style="padding:20px">No stories found.</p>';
    return;
  }
  stories.forEach(s=> grid.appendChild(mkCard(s)));
}

// Function to render categorized stories
function renderCategories(stories) {
  const categoriesContainer = document.getElementById('categories-list');
  categoriesContainer.innerHTML = '';
  
  if(stories.length===0){
    categoriesContainer.innerHTML='<p style="padding:20px">No stories found.</p>';
    return;
  }
  
  // Group stories by theme
  const storiesByTheme = {};
  stories.forEach(story => {
    const theme = story.theme || 'Other';
    if (!storiesByTheme[theme]) {
      storiesByTheme[theme] = [];
    }
    storiesByTheme[theme].push(story);
  });
  
  // Create a section for each theme
  for (const [theme, themeStories] of Object.entries(storiesByTheme)) {
    const themeSection = document.createElement('div');
    themeSection.className = 'theme-section';
    
    const themeHeader = document.createElement('h3');
    themeHeader.textContent = theme;
    themeHeader.className = 'theme-header';
    themeSection.appendChild(themeHeader);
    
    const themeGrid = document.createElement('div');
    themeGrid.className = 'grid'; // Reuse the existing grid class
    
    themeStories.forEach(story => {
      themeGrid.appendChild(mkCard(story));
    });
    
    themeSection.appendChild(themeGrid);
    categoriesContainer.appendChild(themeSection);
  }
}

// Function to get all unique tags from stories
function getAllTags(stories) {
  const allTags = new Set();
  stories.forEach(story => {
    if (story.tags && Array.isArray(story.tags)) {
      story.tags.forEach(tag => allTags.add(tag));
    }
  });
  return Array.from(allTags).sort();
}

// Function to render tag filter UI
function renderTagFilters(stories) {
  const tags = getAllTags(stories);
  if (tags.length === 0) return '';
  
  let filtersHtml = '<div class="tag-filters"><h3>Filter by Tag:</h3><div class="tags-container">';
  tags.forEach(tag => {
    filtersHtml += `<button class="tag-btn" data-tag="${tag}">${tag}</button>`;
  });
  filtersHtml += '<button class="tag-btn clear-filter" data-tag="all">Clear Filter</button></div></div>';
  return filtersHtml;
}

// Function to filter stories by tag
function filterStoriesByTag(stories, tag) {
  if (tag === 'all') return stories;
  return stories.filter(story => 
    story.tags && Array.isArray(story.tags) && story.tags.includes(tag)
  );
}

// Function to render stories with tag filtering
function renderStoriesWithFilters(stories) {
  const grid = document.getElementById('grid');
  
  // Create filters HTML
  const filtersHtml = renderTagFilters(stories);
  
  // Clear grid and add filters at top
  grid.innerHTML = filtersHtml + '<div id="filtered-stories-grid" class="grid"></div>';
  
  // Add event listeners to tag buttons
  document.querySelectorAll('.tag-btn').forEach(button => {
    button.addEventListener('click', () => {
      // Remove active class from all buttons
      document.querySelectorAll('.tag-btn').forEach(btn => {
        btn.classList.remove('active');
      });
      
      // Add active class to clicked button
      button.classList.add('active');
      
      // Filter stories by selected tag
      const selectedTag = button.getAttribute('data-tag');
      const filteredStories = filterStoriesByTag(stories, selectedTag);
      renderFilteredStoriesGrid(filteredStories);
    });
  });
  
  // Render all stories by default
  renderFilteredStoriesGrid(stories);
}

// Function to render the filtered stories grid
function renderFilteredStoriesGrid(stories) {
  const filteredGrid = document.getElementById('filtered-stories-grid');
  filteredGrid.innerHTML = '';
  
  if(stories.length === 0) {
    filteredGrid.innerHTML = '<p style="padding:20px; grid-column: 1 / -1;">No stories match this filter.</p>';
    return;
  }
  
  stories.forEach(s => filteredGrid.appendChild(mkCard(s)));
}

function openModal(story){
  document.getElementById('modal').classList.remove('hidden');
  document.getElementById('mTitle').textContent = story.title;
  document.getElementById('mMeta').textContent = story.date + ' • ' + story.location;
  document.getElementById('mImg').src = story.image || story.thumbnail || 'images/placeholder.jpg';
  document.getElementById('mBody').innerHTML = story.body_html || ('<p>'+ (story.body || '') +'</p>');
  const srcDiv = document.getElementById('mSources');
  srcDiv.innerHTML = '<strong>Sources:</strong>';
  const ul = document.createElement('ul');
  (story.sources||[]).forEach(s=>{
    const li = document.createElement('li');
    li.innerHTML = '<a href="'+s.url+'" target="_blank" rel="noopener">'+s.name+'</a>';
    ul.appendChild(li);
  });
  srcDiv.appendChild(ul);
}

function closeModal(){ document.getElementById('modal').classList.add('hidden'); }

// Tab functionality
function setupTabs() {
  const tabButtons = document.querySelectorAll('.tab-button');
  const tabContents = document.querySelectorAll('.tab-content');
  
  tabButtons.forEach(button => {
    button.addEventListener('click', () => {
      // Remove active class from all buttons and contents
      tabButtons.forEach(btn => btn.classList.remove('active'));
      tabContents.forEach(content => content.style.display = 'none');
      
      // Add active class to clicked button
      button.classList.add('active');
      
      // Show corresponding content
      const tabId = button.getAttribute('data-tab');
      const tabElement = document.getElementById(`${tabId}-tab`);
      if (tabElement) {
        tabElement.style.display = 'block';
        
        // If switching to categories tab, render categorized view
        if (tabId === 'categories') {
          renderCategories(window._stories || []);
        } 
        // If switching to stories tab, render with tag filters
        else if (tabId === 'stories') {
          renderStoriesWithFilters(window._stories || []);
        }
      }
    });
  });
}

document.getElementById('closeModal').addEventListener('click', closeModal);
document.getElementById('darkToggle').addEventListener('click', ()=> document.body.classList.toggle('dark'));

document.getElementById('search').addEventListener('input', async (e)=>{
  const q = e.target.value.trim().toLowerCase();
  const stories = window._stories || [];
  if(!q) {
    // Show all stories on the active tab
    const activeTab = document.querySelector('.tab-button.active').getAttribute('data-tab');
    if (activeTab === 'stories') {
      renderStoriesWithFilters(stories);
    } else if (activeTab === 'categories') {
      renderCategories(stories);
    }
    return;
  }
  
  const filtered = stories.filter(s=> (s.title+s.summary+s.location+s.theme).toLowerCase().includes(q));
  
  // Show filtered results on the active tab
  const activeTab = document.querySelector('.tab-button.active').getAttribute('data-tab');
  if (activeTab === 'stories') {
    renderStoriesWithFilters(filtered);
  } else if (activeTab === 'categories') {
    renderCategories(filtered);
  }
});

// Initialize tabs after DOM is loaded
document.addEventListener('DOMContentLoaded', async () => {
  setupTabs();
  
  // Load and render stories for the default active tab
  const stories = await loadStories();
  window._stories = stories;
  
  // Initialize tag filters for the main stories view
  renderStoriesWithFilters(stories);
});
