// --- STATE MANAGEMENT ---
console.log("JS LOADED");
const INITIAL_SEATS = 100;

function getStore() {
    return JSON.parse(localStorage.getItem('readRoomStore')) || {
        totalSeats: INITIAL_SEATS,
        students: [] // { id, name, branch, year, div, roll, checkInTime, checkOutTime, status: 'Active' | 'CheckedOut' }
    };
}

function saveStore(store) {
    localStorage.setItem('readRoomStore', JSON.stringify(store));
}

function getSession() {
    return JSON.parse(sessionStorage.getItem('readRoomSession')) || {
        currentUser: null // { role: 'Student' | 'Admin', data: studentObj | null }
    };
}

function saveSession(session) {
    sessionStorage.setItem('readRoomSession', JSON.stringify(session));
}

function getOccupiedSeats() {
    const store = getStore();
    return store.students.filter(s => s.status === 'Active').length;
}

// --- INITIALIZATION ---
document.addEventListener("DOMContentLoaded", () => {
    initTheme();
    checkAuth();
});

// --- THEME MANAGEMENT ---
const themeToggle = document.getElementById("theme-toggle");
function initTheme() {
    const isDark = localStorage.getItem("readRoomTheme") === "dark";
    if (isDark) {
        document.body.classList.add("dark-theme");
        document.body.classList.remove("light-theme");
        themeToggle.innerHTML = '<i class="fas fa-sun"></i>';
    } else {
        document.body.classList.add("light-theme");
        document.body.classList.remove("dark-theme");
        themeToggle.innerHTML = '<i class="fas fa-moon"></i>';
    }
}

themeToggle.addEventListener("click", () => {
    const isDark = document.body.classList.toggle("dark-theme");
    document.body.classList.toggle("light-theme");
    localStorage.setItem("readRoomTheme", isDark ? "dark" : "light");
    themeToggle.innerHTML = isDark ? '<i class="fas fa-sun"></i>' : '<i class="fas fa-moon"></i>';
});


// --- VIEW UTILS ---
const views = {
    login: document.getElementById("view-login"),
    studentDashboard: document.getElementById("view-student-dashboard"),
    adminDashboard: document.getElementById("view-admin-dashboard")
};
const logoutBtn = document.getElementById("logout-btn");

function showView(viewName) {
    Object.values(views).forEach(el => el.classList.remove('active'));
    views[viewName].classList.add('active');

    if (viewName === 'login') {
        logoutBtn.classList.add('hidden');
    } else {
        logoutBtn.classList.remove('hidden');
    }
}

function checkAuth() {
    const session = getSession();
    if (session.currentUser) {
        if (session.currentUser.role === 'Student') {
            loadStudentDashboard();
            showView('studentDashboard');
        } else if (session.currentUser.role === 'Admin') {
            loadAdminDashboard();
            showView('adminDashboard');
        }
    } else {
        showView('login');
    }
}

function handleLogout() {
    const session = getSession();
    session.currentUser = null;
    saveSession(session);
    showView('login');
}

// --- LOGIN LOGIC ---
const studentTabBtn = document.querySelector('.tab-btn:nth-child(1)');
const adminTabBtn = document.querySelector('.tab-btn:nth-child(2)');
const studentForm = document.getElementById('student-login-form');
const adminForm = document.getElementById('admin-login-form');

function switchLoginTab(tab) {
    if (tab === 'student') {
        studentTabBtn.classList.add('active');
        adminTabBtn.classList.remove('active');
        studentForm.classList.add('active');
        adminForm.classList.remove('active');
    } else {
        adminTabBtn.classList.add('active');
        studentTabBtn.classList.remove('active');
        adminForm.classList.add('active');
        studentForm.classList.remove('active');
    }
}

function handleStudentLogin(e) {
     console.log("🔥 FUNCTION CALLED");
    alert("FUNCTION TRIGGERED"); 
    console.log("✅ handleStudentLogin() CALLED - Form Submit Triggered");
    e.preventDefault();
    console.log("FUNCTION CALLED");

    const name = document.getElementById('student-name').value.trim();
    const branch = document.getElementById('student-branch').value;
    const year = document.getElementById('student-year').value;
    const div = document.getElementById('student-div').value;
    const roll = document.getElementById('student-roll').value;

    console.log("📝 Form data collected:", { name, branch, year, div, roll });

    if (!name || !branch || !year || !div || !roll) {
        console.error("❌ Form validation failed - missing fields");
        showError('student-login-error', 'Please fill in all fields.');
        return;
    }

    // Prepare data for backend
    const data = {
        name: name,
        branch: branch,
        year: year,
        division: div,
        roll: roll
    };

    console.log("🚀 Calling sendDataToBackend with data:", data);
    // ✅ CALL BACKEND AND WAIT FOR RESPONSE
    sendDataToBackend(data).then(success => {
        console.log("✅ Backend response received. Success:", success);
        if (!success) {
            console.warn("⚠️ Backend call failed, but continuing with local login");
        }

        // ✅ PROCEED WITH LOCAL UI STATE (regardless of backend response)
        const store = getStore();

        // Check if student already exists in active session
        let existingStudent = store.students.find(s =>
            s.name.toLowerCase() === name.toLowerCase() &&
            s.branch === branch &&
            s.year === year &&
            s.roll === roll &&
            s.status === 'Active'
        );

        let studentData = existingStudent;
        if (!studentData) {
            studentData = {
                id: Date.now().toString(),
                name, branch, year, div, roll,
                checkInTime: null,
                checkOutTime: null,
                status: 'CheckedOut'
            };
        }

        const session = getSession();
        session.currentUser = {
            role: 'Student',
            data: studentData
        };
        saveSession(session);
        saveStore(store);

        loadStudentDashboard();
        showView('studentDashboard');
    });
}

function handleAdminLogin(e) {
    e.preventDefault();
    const role = document.getElementById('admin-role').value;
    const user = document.getElementById('admin-username').value;
    const pass = document.getElementById('admin-password').value;

    if (user === 'admin' && pass === 'admin123') {
        const session = getSession();
        session.currentUser = { role: 'Admin', data: { role, username: user } };
        saveSession(session);
        loadAdminDashboard();
        showView('adminDashboard');
    } else {
        showError('admin-login-error', 'Invalid Credentials! Use admin / admin123');
    }
}

function showError(elId, msg) {
    const el = document.getElementById(elId);
    el.textContent = msg;
    setTimeout(() => el.textContent = '', 3000);
}

// --- STUDENT DASHBOARD LOGIC ---
function loadStudentDashboard() {
    const store = getStore();
    const session = getSession();
    const currentStudentInfo = session.currentUser.data;

    // Get fresh data in case of updates
    const refreshedStudent = store.students.find(s => s.id === currentStudentInfo.id) || currentStudentInfo;
    session.currentUser.data = refreshedStudent;
    saveSession(session);

    const occupied = getOccupiedSeats();
    document.getElementById('student-total-seats').textContent = store.totalSeats;
    document.getElementById('student-occupied-seats').textContent = occupied;
    document.getElementById('student-vacant-seats').textContent = store.totalSeats - occupied;

    document.getElementById('student-welcome-msg').textContent = `Welcome, ${refreshedStudent.name}`;

    const badge = document.getElementById('student-status-badge');
    const badgeText = document.getElementById('student-status-text');
    const btnIn = document.getElementById('btn-checkin');
    const btnOut = document.getElementById('btn-checkout');
    const sessionInfo = document.getElementById('active-session-info');
    const sessionTime = document.getElementById('session-time');

    if (refreshedStudent.status === 'Active') {
        badge.classList.remove('inactive');
        badge.classList.add('active');
        badgeText.textContent = "Status: Checked In";
        btnIn.classList.add('hidden');
        btnOut.classList.remove('hidden');
        sessionInfo.classList.remove('hidden');
        sessionTime.textContent = new Date(refreshedStudent.checkInTime).toLocaleString();
    } else {
        badge.classList.add('inactive');
        badge.classList.remove('active');
        badgeText.textContent = "Status: Not Checked In";
        btnIn.classList.remove('hidden');
        btnOut.classList.add('hidden');
        sessionInfo.classList.add('hidden');
    }
}

function studentCheckIn() {
    const store = getStore();
    const session = getSession();
    const occupied = getOccupiedSeats();

    if (occupied >= store.totalSeats) {
        showError('student-session-error', "Sorry, no vacant seats available.");
        return;
    }

    let currentStudent = session.currentUser.data;
    if (currentStudent.status === "Active") return;

    currentStudent.checkInTime = new Date().toISOString();
    currentStudent.checkOutTime = null;
    currentStudent.status = "Active";

    // Add to student history list or update if exists
    const idx = store.students.findIndex(s => s.id === currentStudent.id);
    if (idx !== -1) {
        store.students[idx] = currentStudent;
    } else {
        store.students.push(currentStudent);
    }

    session.currentUser.data = currentStudent;
    saveSession(session);
    saveStore(store);

    loadStudentDashboard();
    showModal("Success", "You have successfully checked in to the reading room.");
}

function studentCheckOut() {
    const store = getStore();
    const session = getSession();
    let currentStudent = session.currentUser.data;

    if (currentStudent.status !== "Active") return;

    currentStudent.checkOutTime = new Date().toISOString();
    currentStudent.status = "CheckedOut";

    const idx = store.students.findIndex(s => s.id === currentStudent.id);
    if (idx !== -1) {
        store.students[idx] = currentStudent;
    }

    session.currentUser.data = currentStudent;
    saveSession(session);
    saveStore(store);

    // ✅ Sync checkout to backend DB (updates logs table)
    sendCheckoutToBackend(currentStudent.roll);

    loadStudentDashboard();

    showModal("Success", "You have checked out. Have a great day!");
}

// --- ADMIN DASHBOARD LOGIC ---
let studentToForceCheckout = null;

function loadAdminDashboard() {
    const store = getStore();
    const occupied = getOccupiedSeats();

    document.getElementById('admin-total-seats').textContent = store.totalSeats;
    document.getElementById('admin-occupied-seats').textContent = occupied;
    document.getElementById('admin-vacant-seats').textContent = store.totalSeats - occupied;

    renderAdminTable();
}

function renderAdminTable(filterText = "") {
    const store = getStore();
    const tbody = document.getElementById('admin-student-tbody');
    const emptyState = document.getElementById('admin-empty-state');
    const tableEl = document.querySelector('.table-responsive');

    tbody.innerHTML = '';

    // Show only active students for real-time occupancy
    let activeStudents = store.students.filter(s => s.status === 'Active');

    if (filterText) {
        const ft = filterText.toLowerCase();
        activeStudents = activeStudents.filter(s =>
            s.name.toLowerCase().includes(ft) ||
            s.roll.toString().includes(ft) ||
            s.branch.toLowerCase().includes(ft)
        );
    }

    if (activeStudents.length === 0) {
        tableEl.classList.add('hidden');
        emptyState.classList.remove('hidden');
        return;
    }

    tableEl.classList.remove('hidden');
    emptyState.classList.add('hidden');

    // Sort by checkInTime descending
    activeStudents.sort((a, b) => new Date(b.checkInTime) - new Date(a.checkInTime));

    activeStudents.forEach(stu => {
        const d = new Date(stu.checkInTime);
        const timeStr = d.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });

        const tr = document.createElement('tr');
        tr.innerHTML = `
            <td>
                <div class="student-info-cell">
                    <div class="avatar-sm">${stu.name.charAt(0).toUpperCase()}</div>
                    <div class="student-info-text">
                        <strong>${escapeHTML(stu.name)}</strong>
                        <small>Roll No: ${escapeHTML(stu.roll)}</small>
                    </div>
                </div>
            </td>
            <td>
                <div class="student-info-text">
                    <strong>${escapeHTML(stu.branch)}</strong>
                    <small>${escapeHTML(stu.year)} - Div ${escapeHTML(stu.div)}</small>
                </div>
            </td>
            <td><i class="far fa-clock text-muted"></i> ${timeStr}</td>
            <td><span class="badge badge-success">Present</span></td>
            <td class="text-center">
                <button class="btn-danger p-2 px-3 border-radius-small tooltip-btn" onclick="promptForceCheckout('${stu.id}', '${escapeHTML(stu.name)}')">
                    <i class="fas fa-sign-out-alt"></i> Checkout
                </button>
            </td>
        `;
        tbody.appendChild(tr);
    });
}

function filterAdminTable() {
    const searchTerm = document.getElementById('admin-search-input').value;
    renderAdminTable(searchTerm);
}

function promptForceCheckout(id, name) {
    studentToForceCheckout = id;
    document.getElementById('confirm-student-name').textContent = name;
    document.getElementById('confirm-modal').classList.remove('hidden');
}

function closeConfirmModal() {
    studentToForceCheckout = null;
    document.getElementById('confirm-modal').classList.add('hidden');
}

document.getElementById('confirm-checkout-btn').addEventListener('click', () => {
    if (studentToForceCheckout) {
        forceCheckout(studentToForceCheckout);
        closeConfirmModal();
    }
});

function forceCheckout(id) {
    const store = getStore();
    const idx = store.students.findIndex(s => s.id === id);
    if (idx !== -1) {
        const studentRoll = store.students[idx].roll;
        store.students[idx].status = 'CheckedOut';
        store.students[idx].checkOutTime = new Date().toISOString();
        saveStore(store);

        // ✅ Sync force-checkout to backend DB (updates logs table)
        sendCheckoutToBackend(studentRoll);

        loadAdminDashboard();
        showModal("Success", "Student manually checked out.");
    }
}

// --- GLOBALS ---
function showModal(title, msg) {
    document.getElementById('modal-title').textContent = title;
    document.getElementById('modal-msg').textContent = msg;
    document.getElementById('success-modal').classList.remove('hidden');
}

function closeModal() {
    document.getElementById('success-modal').classList.add('hidden');
}

function escapeHTML(str) {
    return str.toString().replace(/[&<>'"]/g,
        tag => ({
            '&': '&amp;',
            '<': '&lt;',
            '>': '&gt;',
            "'": '&#39;',
            '"': '&quot;'
        }[tag])
    );
}

// Global Poll for updates if in admin dashboard
setInterval(() => {
    const session = getSession();
    if (session.currentUser && session.currentUser.role === 'Admin') {
        const searchInput = document.getElementById('admin-search-input');
        if (!searchInput || (searchInput && !searchInput.matches(':focus'))) {
            loadAdminDashboard();
        }
    }
}, 3000);
async function sendDataToBackend(data) {
    try {
        console.log("📡 Sending data to backend:", data);

        const response = await fetch("http://127.0.0.1:5000/login", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        console.log("📥 Response received:", response);

        const result = await response.json();
        console.log("✅ Backend result:", result);

        return true;

    } catch (error) {
        console.error("❌ ERROR sending data:", error);
        return false;
    }
}

async function sendCheckoutToBackend(roll) {
    try {
        console.log("📡 Sending checkout to backend for roll:", roll);

        const response = await fetch("http://127.0.0.1:5000/checkout", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ roll: roll })
        });

        const result = await response.json();
        console.log("✅ Checkout backend result:", result);
        return true;

    } catch (error) {
        console.error("❌ ERROR sending checkout:", error);
        return false;
    }
}