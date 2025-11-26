class VotingSystem {
    constructor() {
        // Default Configuration
        this.adminPassword = "admin123";
        this.organizationEmail = "organization@gmail.com";
        this.masterKey = "";
        this.masterKeyUsed = false;
        this.otp = "";
        this.otpCreationTime = null;

        // Runtime State
        this.currentStudentId = null;
        this.currentCategoryIndex = 0;
        this.currentSelections = {};
        
        // Data Storage
        this.categories = {};
        this.voters = []; // Array of student IDs
        this.totalVotes = 0;

        // Default Categories Data (Fallback if no localStorage)
        this.defaultCategories = {
            "Sports": [
                { id: 1, name: "Nabajit", votes: 0, details: "Cricket Captain" },
                { id: 2, name: "Vitali", votes: 0, details: "Basketball Player" },
                { id: 3, name: "Rakesh", votes: 0, details: "Football Player" },
                { id: 4, name: "Anup", votes: 0, details: "Athletics" },
                { id: 5, name: "Djnsn", votes: 0, details: "Swimming" }
            ],
            "Academic": [
                { id: 6, name: "Anjali Mishra", votes: 0, details: "Science Topper" },
                { id: 7, name: "Rahul Verma", votes: 0, details: "Maths Expert" },
                { id: 8, name: "Neha Gupta", votes: 0, details: "Research Scholar" },
                { id: 9, name: "Karan Malhotra", votes: 0, details: "Academic Leader" },
                { id: 10, name: "Pooja Joshi", votes: 0, details: "Study Coordinator" }
            ],
            "Cultural": [
                { id: 11, name: "Divya Nair", votes: 0, details: "Classical Dancer" },
                { id: 12, name: "Rohit Mehta", votes: 0, details: "Singer" },
                { id: 13, name: "Ananya Das", votes: 0, details: "Drama Artist" },
                { id: 14, name: "Siddharth Roy", votes: 0, details: "Painter" },
                { id: 15, name: "Meera Krishnan", votes: 0, details: "Musician" }
            ],
            "Leadership": [
                { id: 16, name: "Arjun Kapoor", votes: 0, details: "Student President" },
                { id: 17, name: "Nisha Reddy", votes: 0, details: "Vice President" },
                { id: 18, name: "Varun Singh", votes: 0, details: "Secretary" },
                { id: 19, name: "Ishaani Roy", votes: 0, details: "Treasurer" },
                { id: 20, name: "Kunal Basu", votes: 0, details: "Coordinator" }
            ],
            "English Leader": [
                { id: 21, name: "Tanya Sen", votes: 0, details: "Debate Champion" },
                { id: 22, name: "Rohan Banerjee", votes: 0, details: "Public Speaker" },
                { id: 23, name: "Anjali Chatterjee", votes: 0, details: "Writer" },
                { id: 24, name: "Soham Das", votes: 0, details: "Poet" },
                { id: 25, name: "Priyanka Roy", votes: 0, details: "Orator" }
            ],
            "Assamese Leader": [
                { id: 26, name: "Bhabesh Kalita", votes: 0, details: "Cultural Ambassador" },
                { id: 27, name: "Monalisa Saikia", votes: 0, details: "Language Expert" },
                { id: 28, name: "Hiren Bora", votes: 0, details: "Traditional Artist" },
                { id: 29, name: "Jahnvi Sharma", votes: 0, details: "Folk Singer" },
                { id: 30, name: "Dipankar Das", votes: 0, details: "Cultural Leader" }
            ],
            "Social Service Leader": [
                { id: 31, name: "Rima Choudhury", votes: 0, details: "NGO Volunteer" },
                { id: 32, name: "Abhishek Roy", votes: 0, details: "Community Worker" },
                { id: 33, name: "Sunita Patel", votes: 0, details: "Social Activist" },
                { id: 34, name: "Manish Kumar", votes: 0, details: "Charity Organizer" },
                { id: 35, name: "Lipika Das", votes: 0, details: "Volunteer Leader" }
            ],
            "Arts": [
                { id: 36, name: "Ritwik Sen", votes: 0, details: "Fine Artist" },
                { id: 37, name: "Tanvi Malhotra", votes: 0, details: "Sculptor" },
                { id: 38, name: "Arpita Bose", votes: 0, details: "Photographer" },
                { id: 39, name: "Sayan Dutta", votes: 0, details: "Graphic Designer" },
                { id: 40, name: "Nandini Roy", votes: 0, details: "Painter" }
            ],
            "Science": [
                { id: 41, name: "Dr. Ankit Verma", votes: 0, details: "Research Scientist" },
                { id: 42, name: "Dr. Sneha Joshi", votes: 0, details: "Lab Coordinator" },
                { id: 43, name: "Rahul Mehta", votes: 0, details: "Science Innovator" },
                { id: 44, name: "Priya Nair", votes: 0, details: "Experiment Expert" },
                { id: 45, name: "Vikram Das", votes: 0, details: "Tech Researcher" }
            ],
            "Debate": [
                { id: 46, name: "Anirban Ghosh", votes: 0, details: "Debate Champion" },
                { id: 47, name: "Sreemoyee Das", votes: 0, details: "Public Speaker" },
                { id: 48, name: "Rajdeep Roy", votes: 0, details: "Orator" },
                { id: 49, name: "Ishita Sen", votes: 0, details: "Argument Expert" },
                { id: 50, name: "Abhinav Kumar", votes: 0, details: "Discussion Leader" }
            ],
            "Environment": [
                { id: 51, name: "Green Earth Club", votes: 0, details: "Eco Warrior" },
                { id: 52, name: "Nature Lovers", votes: 0, details: "Environmentalist" },
                { id: 53, name: "Eco Savers", votes: 0, details: "Climate Activist" },
                { id: 54, name: "Green Team", votes: 0, details: "Sustainability Expert" },
                { id: 55, name: "Earth Protectors", votes: 0, details: "Conservationist" }
            ],
            "Media": [
                { id: 56, name: "News Team", votes: 0, details: "Media Coordinator" },
                { id: 57, name: "Press Club", votes: 0, details: "Journalist" },
                { id: 58, name: "Media House", votes: 0, details: "Reporter" },
                { id: 59, name: "Broadcast Team", votes: 0, details: "Anchor" },
                { id: 60, name: "Digital Media", votes: 0, details: "Content Creator" }
            ],
            "Technology": [
                { id: 61, name: "Tech Innovators", votes: 0, details: "Programmer" },
                { id: 62, name: "Code Masters", votes: 0, details: "Developer" },
                { id: 63, name: "Digital Wizards", votes: 0, details: "IT Expert" },
                { id: 64, name: "Tech Gurus", votes: 0, details: "Software Engineer" },
                { id: 65, name: "Innovation Team", votes: 0, details: "Tech Leader" }
            ],
            "Community": [
                { id: 66, name: "Community Builders", votes: 0, details: "Social Worker" },
                { id: 67, name: "Unity Group", votes: 0, details: "Community Leader" },
                { id: 68, name: "Harmony Team", votes: 0, details: "Volunteer" },
                { id: 69, name: "Together Group", votes: 0, details: "Organizer" },
                { id: 70, name: "Community First", votes: 0, details: "Coordinator" }
            ]
        };

        this.init();
    }

    init() {
        this.loadData();
        this.updateWelcomeStats();
        
        // Event Listeners
        document.getElementById('admin-password-input').addEventListener('keypress', (e) => {
            if (e.key === 'Enter') this.verifyAdminPassword();
        });
    }

    // --- Persistence ---
    loadData() {
        const savedData = localStorage.getItem('electionData');
        if (savedData) {
            const data = JSON.parse(savedData);
            this.categories = data.categories;
            this.voters = data.voters;
            this.totalVotes = data.totalVotes;
            this.adminPassword = data.adminPassword;
            this.masterKey = data.masterKey;
            this.masterKeyUsed = data.masterKeyUsed;
        } else {
            this.categories = JSON.parse(JSON.stringify(this.defaultCategories));
            this.saveData();
        }
    }

    saveData() {
        const data = {
            categories: this.categories,
            voters: this.voters,
            totalVotes: this.totalVotes,
            adminPassword: this.adminPassword,
            masterKey: this.masterKey,
            masterKeyUsed: this.masterKeyUsed
        };
        localStorage.setItem('electionData', JSON.stringify(data));
    }

    // --- Navigation ---
    showScreen(screenId) {
        document.querySelectorAll('.screen').forEach(s => s.classList.remove('active'));
        document.getElementById(screenId).classList.add('active');
    }

    showWelcomeScreen() {
        this.updateWelcomeStats();
        this.showScreen('welcome-screen');
    }

    showAdminLoginScreen() {
        this.showScreen('admin-login-screen');
        document.getElementById('admin-password-input').value = '';
        document.getElementById('otp-input').value = '';
        document.getElementById('master-key-input').value = '';
        document.getElementById('otp-status').textContent = '';
    }

    showVerificationScreen() {
        this.showScreen('verification-screen');
        document.getElementById('student-id-input').value = '';
    }

    // --- Voting Logic ---
    updateWelcomeStats() {
        document.getElementById('welcome-total-votes').textContent = this.totalVotes;
        document.getElementById('welcome-voters-count').textContent = this.voters.length;
        document.getElementById('welcome-categories-count').textContent = Object.keys(this.categories).length;
    }

    verifyAndStartVoting() {
        const studentId = document.getElementById('student-id-input').value.trim();
        
        if (!studentId) {
            this.showToast('Please enter your Student ID', 'error');
            return;
        }

        if (this.voters.includes(studentId)) {
            this.showToast('This student has already voted!', 'error');
            return;
        }

        this.currentStudentId = studentId;
        this.currentCategoryIndex = 0;
        this.currentSelections = {};
        this.renderVotingScreen();
        this.showScreen('voting-screen');
    }

    renderVotingScreen() {
        const categoryNames = Object.keys(this.categories);
        const currentCategoryName = categoryNames[this.currentCategoryIndex];
        const candidates = this.categories[currentCategoryName];

        // Update Header
        document.getElementById('category-progress-text').textContent = `Category ${this.currentCategoryIndex + 1} of ${categoryNames.length}`;
        document.getElementById('category-name-display').textContent = currentCategoryName;
        document.getElementById('current-category-title').textContent = `🏅 ${currentCategoryName} Category`;
        
        // Progress Bar
        const progressPercent = ((this.currentCategoryIndex + 1) / categoryNames.length) * 100;
        document.getElementById('voting-progress-bar').style.width = `${progressPercent}%`;

        // Render Candidates
        const container = document.getElementById('candidates-container');
        container.innerHTML = '';

        candidates.forEach(candidate => {
            const isSelected = this.currentSelections[currentCategoryName]?.id === candidate.id;
            const card = document.createElement('div');
            card.className = `candidate-card ${isSelected ? 'selected' : ''}`;
            card.innerHTML = `
                <div class="card-image">
                    <i class="fas fa-user-circle fa-5x" style="color: #ccc;"></i>
                </div>
                <div class="card-content">
                    <h3 class="candidate-name">${candidate.name}</h3>
                    <p class="candidate-details">${candidate.details}</p>
                    <p class="candidate-id">ID: ${candidate.id}</p>
                    <button class="select-btn" onclick="app.selectCandidate('${currentCategoryName}', ${candidate.id})">
                        ${isSelected ? 'Selected' : 'Select'}
                    </button>
                </div>
            `;
            container.appendChild(card);
        });

        // Buttons
        document.getElementById('prev-category-btn').classList.toggle('hidden', this.currentCategoryIndex === 0);
        document.getElementById('submit-votes-btn').classList.toggle('hidden', this.currentCategoryIndex !== categoryNames.length - 1);
    }

    selectCandidate(category, candidateId) {
        const candidate = this.categories[category].find(c => c.id === candidateId);
        this.currentSelections[category] = candidate;
        
        this.showToast(`Selected ${candidate.name}`, 'success');
        this.renderVotingScreen(); // Re-render to show selection state

        // Auto advance after short delay
        setTimeout(() => {
            if (this.currentCategoryIndex < Object.keys(this.categories).length - 1) {
                this.currentCategoryIndex++;
                this.renderVotingScreen();
            }
        }, 800);
    }

    previousCategory() {
        if (this.currentCategoryIndex > 0) {
            this.currentCategoryIndex--;
            this.renderVotingScreen();
        }
    }

    submitAllVotes() {
        const categoryNames = Object.keys(this.categories);
        const missing = categoryNames.filter(cat => !this.currentSelections[cat]);

        if (missing.length > 0) {
            this.showToast(`Please select candidates for: ${missing.join(', ')}`, 'error');
            return;
        }

        if (!confirm('Are you sure you want to submit your votes? This cannot be undone.')) return;

        // Record Votes
        categoryNames.forEach(cat => {
            const selectedId = this.currentSelections[cat].id;
            const candidate = this.categories[cat].find(c => c.id === selectedId);
            candidate.votes++;
        });

        this.voters.push(this.currentStudentId);
        this.totalVotes++;
        this.saveData();

        this.showToast('Votes submitted successfully!', 'success');
        this.showWelcomeScreen();
    }

    // --- Admin Logic ---
    togglePassword(inputId) {
        const input = document.getElementById(inputId);
        input.type = input.type === 'password' ? 'text' : 'password';
    }

    verifyAdminPassword() {
        const input = document.getElementById('admin-password-input').value;
        if (input === this.adminPassword) {
            this.showAdminDashboard();
        } else {
            this.showToast('Incorrect Password', 'error');
        }
    }

    sendOTP() {
        this.otp = Math.floor(100000 + Math.random() * 900000).toString();
        this.otpCreationTime = Date.now();
        
        // Mock Email Sending
        console.log(`[MOCK EMAIL] To: ${this.organizationEmail}, OTP: ${this.otp}`);
        alert(`[MOCK EMAIL]\n\nTo: ${this.organizationEmail}\nSubject: Admin OTP\n\nYour OTP is: ${this.otp}`);
        
        document.getElementById('otp-status').textContent = `OTP sent to ${this.organizationEmail}`;
        document.getElementById('otp-status').style.color = 'green';
    }

    verifyOTP() {
        const input = document.getElementById('otp-input').value;
        if (!this.otp) {
            this.showToast('Please request an OTP first', 'error');
            return;
        }

        if (input === this.otp) {
            // Generate Master Key
            const chars = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789!@#$%^&*';
            let key = '';
            for (let i = 0; i < 16; i++) key += chars.charAt(Math.floor(Math.random() * chars.length));
            
            this.masterKey = key;
            this.masterKeyUsed = false;
            this.saveData();
            
            document.getElementById('master-key-input').value = key;
            this.showToast('Master Key Generated!', 'success');
            this.otp = ""; // Invalidate OTP
        } else {
            this.showToast('Invalid OTP', 'error');
        }
    }

    verifyMasterKey() {
        const input = document.getElementById('master-key-input').value;
        if (input === this.masterKey && !this.masterKeyUsed) {
            this.masterKeyUsed = true;
            this.saveData();
            this.showToast('Master Key Accepted', 'success');
            this.showAdminDashboard();
        } else {
            this.showToast('Invalid or Used Master Key', 'error');
        }
    }

    showAdminDashboard() {
        this.showScreen('admin-dashboard-screen');
        document.getElementById('dash-total-votes').textContent = this.totalVotes;
        document.getElementById('dash-voters-count').textContent = this.voters.length;
        document.getElementById('dash-categories-count').textContent = Object.keys(this.categories).length;
    }

    // --- Results Logic ---
    showResultsScreen() {
        this.showScreen('results-screen');
        const tabsContainer = document.getElementById('results-tabs');
        const contentContainer = document.getElementById('results-content');
        
        tabsContainer.innerHTML = '';
        contentContainer.innerHTML = '';

        Object.keys(this.categories).forEach((category, index) => {
            // Create Tab
            const tab = document.createElement('button');
            tab.className = `tab-btn ${index === 0 ? 'active' : ''}`;
            tab.textContent = category;
            tab.onclick = () => this.renderResultsTable(category, tab);
            tabsContainer.appendChild(tab);
        });

        // Render first category by default
        if (Object.keys(this.categories).length > 0) {
            this.renderResultsTable(Object.keys(this.categories)[0], tabsContainer.firstChild);
        }
    }

    renderResultsTable(category, activeTab) {
        // Update active tab styling
        document.querySelectorAll('.tab-btn').forEach(t => t.classList.remove('active'));
        activeTab.classList.add('active');

        const candidates = [...this.categories[category]].sort((a, b) => b.votes - a.votes);
        const totalCategoryVotes = candidates.reduce((sum, c) => sum + c.votes, 0);

        let html = `
            <h3>${category} Results</h3>
            <table class="results-table">
                <thead>
                    <tr>
                        <th>Rank</th>
                        <th>Candidate</th>
                        <th>Votes</th>
                        <th>Percentage</th>
                    </tr>
                </thead>
                <tbody>
        `;

        candidates.forEach((c, idx) => {
            const percentage = totalCategoryVotes > 0 ? ((c.votes / totalCategoryVotes) * 100).toFixed(1) : 0;
            const medal = idx === 0 ? '🥇' : idx === 1 ? '🥈' : idx === 2 ? '🥉' : '';
            html += `
                <tr>
                    <td><span class="rank-badge">${medal}</span> ${idx + 1}</td>
                    <td>${c.name}</td>
                    <td>${c.votes}</td>
                    <td>
                        <div style="display: flex; align-items: center; gap: 10px;">
                            <div style="flex-grow: 1; height: 6px; background: #eee; border-radius: 3px; width: 100px;">
                                <div style="height: 100%; background: var(--primary); width: ${percentage}%; border-radius: 3px;"></div>
                            </div>
                            <span>${percentage}%</span>
                        </div>
                    </td>
                </tr>
            `;
        });

        html += '</tbody></table>';
        document.getElementById('results-content').innerHTML = html;
    }

    exportResults() {
        let content = "STUDENT ELECTION RESULTS\n=======================\n\n";
        content += `Date: ${new Date().toLocaleString()}\n`;
        content += `Total Votes: ${this.totalVotes}\n`;
        content += `Total Voters: ${this.voters.length}\n\n`;

        Object.keys(this.categories).forEach(cat => {
            content += `${cat.toUpperCase()}\n${'-'.repeat(40)}\n`;
            const candidates = [...this.categories[cat]].sort((a, b) => b.votes - a.votes);
            const total = candidates.reduce((sum, c) => sum + c.votes, 0);
            
            candidates.forEach((c, idx) => {
                const pct = total > 0 ? ((c.votes / total) * 100).toFixed(1) : 0;
                content += `${idx + 1}. ${c.name} - ${c.votes} votes (${pct}%)\n`;
            });
            content += '\n';
        });

        const blob = new Blob([content], { type: 'text/plain' });
        const url = window.URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = `election_results_${Date.now()}.txt`;
        a.click();
        window.URL.revokeObjectURL(url);
    }

    // --- Manage Candidates ---
    showManageCandidatesScreen() {
        this.showScreen('manage-candidates-screen');
        
        // Populate Category Filter
        const filter = document.getElementById('category-filter');
        filter.innerHTML = '<option value="all">All Categories</option>';
        Object.keys(this.categories).forEach(cat => {
            filter.innerHTML += `<option value="${cat}">${cat}</option>`;
        });

        this.filterCandidates();
    }

    filterCandidates() {
        const search = document.getElementById('candidate-search').value.toLowerCase();
        const categoryFilter = document.getElementById('category-filter').value;
        const listContainer = document.getElementById('manage-candidate-list');
        
        listContainer.innerHTML = '';

        Object.keys(this.categories).forEach(cat => {
            if (categoryFilter !== 'all' && cat !== categoryFilter) return;

            this.categories[cat].forEach(c => {
                if (c.name.toLowerCase().includes(search) || c.details.toLowerCase().includes(search)) {
                    const item = document.createElement('div');
                    item.className = 'list-item';
                    item.innerHTML = `<h4>${c.name}</h4><p>${cat} • ID: ${c.id}</p>`;
                    item.onclick = () => this.editCandidate(cat, c.id, item);
                    listContainer.appendChild(item);
                }
            });
        });
    }

    editCandidate(category, id, listItem) {
        document.querySelectorAll('.list-item').forEach(i => i.classList.remove('active'));
        listItem.classList.add('active');

        const candidate = this.categories[category].find(c => c.id === id);
        const editor = document.getElementById('candidate-editor');
        
        editor.innerHTML = `
            <h3>Edit Candidate</h3>
            <form onsubmit="event.preventDefault(); app.updateCandidate('${category}', ${id});">
                <div class="form-group">
                    <label>Name</label>
                    <input type="text" id="edit-name" value="${candidate.name}" required>
                </div>
                <div class="form-group">
                    <label>Details</label>
                    <textarea id="edit-details" rows="3">${candidate.details}</textarea>
                </div>
                <div class="form-group">
                    <label>Votes (Admin Override)</label>
                    <input type="number" id="edit-votes" value="${candidate.votes}" min="0">
                </div>
                <div style="display: flex; gap: 10px;">
                    <button type="submit" class="btn btn-primary">Update</button>
                    <button type="button" class="btn btn-danger" onclick="app.deleteCandidate('${category}', ${id})">Delete</button>
                </div>
            </form>
        `;
    }

    updateCandidate(category, id) {
        const candidate = this.categories[category].find(c => c.id === id);
        candidate.name = document.getElementById('edit-name').value;
        candidate.details = document.getElementById('edit-details').value;
        candidate.votes = parseInt(document.getElementById('edit-votes').value);
        
        this.saveData();
        this.showToast('Candidate updated', 'success');
        this.filterCandidates(); // Refresh list
    }

    deleteCandidate(category, id) {
        if (!confirm('Are you sure? This will permanently delete this candidate.')) return;
        
        this.categories[category] = this.categories[category].filter(c => c.id !== id);
        this.saveData();
        this.showToast('Candidate deleted', 'success');
        
        document.getElementById('candidate-editor').innerHTML = `
            <div class="empty-state"><i class="fas fa-user-edit"></i><p>Select a candidate to edit</p></div>
        `;
        this.filterCandidates();
    }

    showAddCandidateModal() {
        const modal = document.getElementById('add-candidate-modal');
        const select = document.getElementById('new-candidate-category');
        
        select.innerHTML = '';
        Object.keys(this.categories).forEach(cat => {
            select.innerHTML += `<option value="${cat}">${cat}</option>`;
        });

        modal.classList.add('active');
    }

    closeModal(modalId) {
        document.getElementById(modalId).classList.remove('active');
    }

    saveNewCandidate() {
        const name = document.getElementById('new-candidate-name').value;
        const category = document.getElementById('new-candidate-category').value;
        const details = document.getElementById('new-candidate-details').value;

        // Generate ID
        let maxId = 0;
        Object.values(this.categories).flat().forEach(c => maxId = Math.max(maxId, c.id));
        const newId = maxId + 1;

        this.categories[category].push({
            id: newId,
            name: name,
            votes: 0,
            details: details
        });

        this.saveData();
        this.showToast('New candidate added', 'success');
        this.closeModal('add-candidate-modal');
        
        // Reset form
        document.getElementById('add-candidate-form').reset();
        
        if (document.getElementById('manage-candidates-screen').classList.contains('active')) {
            this.filterCandidates();
        }
    }

    changePassword() {
        const newPass = prompt("Enter new admin password:");
        if (newPass && newPass.length >= 4) {
            this.adminPassword = newPass;
            this.saveData();
            this.showToast('Password updated successfully', 'success');
        } else if (newPass) {
            this.showToast('Password must be at least 4 characters', 'error');
        }
    }

    resetElection() {
        if (confirm('WARNING: This will delete ALL votes and reset the election. Are you sure?')) {
            this.categories = JSON.parse(JSON.stringify(this.defaultCategories));
            this.voters = [];
            this.totalVotes = 0;
            this.saveData();
            this.showToast('Election reset successfully', 'success');
            this.showAdminDashboard();
        }
    }

    // --- Utilities ---
    showToast(message, type = 'info') {
        const container = document.getElementById('toast-container');
        const toast = document.createElement('div');
        toast.className = `toast ${type}`;
        toast.innerHTML = `
            <i class="fas fa-${type === 'success' ? 'check-circle' : type === 'error' ? 'exclamation-circle' : 'info-circle'}"></i>
            <span>${message}</span>
        `;
        container.appendChild(toast);
        
        setTimeout(() => {
            toast.style.animation = 'slideInRight 0.3s reverse';
            setTimeout(() => toast.remove(), 300);
        }, 3000);
    }
}

// Initialize App
const app = new VotingSystem();
