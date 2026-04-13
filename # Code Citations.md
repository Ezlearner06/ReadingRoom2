# Code Citations

## License: MIT
https://github.com/zacmuturi45/real-estate-platform/blob/3f8799e3e36ef07572ffc85f63308a6a58e28241/frontend/src/Components/SignIn.js

```
✅ **Backend running on http://127.0.0.1:5000**

Here's your **FINAL corrected JavaScript code**:

```javascript
function handleStudentLogin(e) {
    e.preventDefault();

    const name = document.getElementById('student-name').value.trim();
    const branch = document.getElementById('student-branch').value;
    const year = document.getElementById('student-year').value;
    const div = document.getElementById('student-div').value;
    const roll = document.getElementById('student-roll').value;

    if (!name || !branch || !year || !div || !roll) {
        showError('student-login-error', 'Please fill in all fields.');
        return;
    }

    const data = {
        name: name,
        branch: branch,
        year: year,
        division: div,
        roll: roll
    };

    sendDataToBackend(data).then(success => {
        if (!success) {
            console.warn("⚠️ Backend call failed, but continuing with local login");
        }

        const store = getStore();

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

async function sendDataToBackend(data) {
    console.log("🚀 Sending data to backend:", data);
    
    try {
        const response = await fetch("http://127.0.0.1:5000/login", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        console.log("✅ Response status:", response.status);
        console
```


## License: MIT
https://github.com/zacmuturi45/real-estate-platform/blob/3f8799e3e36ef07572ffc85f63308a6a58e28241/frontend/src/Components/SignIn.js

```
✅ **Backend running on http://127.0.0.1:5000**

Here's your **FINAL corrected JavaScript code**:

```javascript
function handleStudentLogin(e) {
    e.preventDefault();

    const name = document.getElementById('student-name').value.trim();
    const branch = document.getElementById('student-branch').value;
    const year = document.getElementById('student-year').value;
    const div = document.getElementById('student-div').value;
    const roll = document.getElementById('student-roll').value;

    if (!name || !branch || !year || !div || !roll) {
        showError('student-login-error', 'Please fill in all fields.');
        return;
    }

    const data = {
        name: name,
        branch: branch,
        year: year,
        division: div,
        roll: roll
    };

    sendDataToBackend(data).then(success => {
        if (!success) {
            console.warn("⚠️ Backend call failed, but continuing with local login");
        }

        const store = getStore();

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

async function sendDataToBackend(data) {
    console.log("🚀 Sending data to backend:", data);
    
    try {
        const response = await fetch("http://127.0.0.1:5000/login", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        console.log("✅ Response status:", response.status);
        console
```


## License: MIT
https://github.com/zacmuturi45/real-estate-platform/blob/3f8799e3e36ef07572ffc85f63308a6a58e28241/frontend/src/Components/SignIn.js

```
✅ **Backend running on http://127.0.0.1:5000**

Here's your **FINAL corrected JavaScript code**:

```javascript
function handleStudentLogin(e) {
    e.preventDefault();

    const name = document.getElementById('student-name').value.trim();
    const branch = document.getElementById('student-branch').value;
    const year = document.getElementById('student-year').value;
    const div = document.getElementById('student-div').value;
    const roll = document.getElementById('student-roll').value;

    if (!name || !branch || !year || !div || !roll) {
        showError('student-login-error', 'Please fill in all fields.');
        return;
    }

    const data = {
        name: name,
        branch: branch,
        year: year,
        division: div,
        roll: roll
    };

    sendDataToBackend(data).then(success => {
        if (!success) {
            console.warn("⚠️ Backend call failed, but continuing with local login");
        }

        const store = getStore();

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

async function sendDataToBackend(data) {
    console.log("🚀 Sending data to backend:", data);
    
    try {
        const response = await fetch("http://127.0.0.1:5000/login", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        console.log("✅ Response status:", response.status);
        console
```


## License: MIT
https://github.com/zacmuturi45/real-estate-platform/blob/3f8799e3e36ef07572ffc85f63308a6a58e28241/frontend/src/Components/SignIn.js

```
✅ **Backend running on http://127.0.0.1:5000**

Here's your **FINAL corrected JavaScript code**:

```javascript
function handleStudentLogin(e) {
    e.preventDefault();

    const name = document.getElementById('student-name').value.trim();
    const branch = document.getElementById('student-branch').value;
    const year = document.getElementById('student-year').value;
    const div = document.getElementById('student-div').value;
    const roll = document.getElementById('student-roll').value;

    if (!name || !branch || !year || !div || !roll) {
        showError('student-login-error', 'Please fill in all fields.');
        return;
    }

    const data = {
        name: name,
        branch: branch,
        year: year,
        division: div,
        roll: roll
    };

    sendDataToBackend(data).then(success => {
        if (!success) {
            console.warn("⚠️ Backend call failed, but continuing with local login");
        }

        const store = getStore();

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

async function sendDataToBackend(data) {
    console.log("🚀 Sending data to backend:", data);
    
    try {
        const response = await fetch("http://127.0.0.1:5000/login", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        console.log("✅ Response status:", response.status);
        console
```


## License: MIT
https://github.com/zacmuturi45/real-estate-platform/blob/3f8799e3e36ef07572ffc85f63308a6a58e28241/frontend/src/Components/SignIn.js

```
✅ **Backend running on http://127.0.0.1:5000**

Here's your **FINAL corrected JavaScript code**:

```javascript
function handleStudentLogin(e) {
    e.preventDefault();

    const name = document.getElementById('student-name').value.trim();
    const branch = document.getElementById('student-branch').value;
    const year = document.getElementById('student-year').value;
    const div = document.getElementById('student-div').value;
    const roll = document.getElementById('student-roll').value;

    if (!name || !branch || !year || !div || !roll) {
        showError('student-login-error', 'Please fill in all fields.');
        return;
    }

    const data = {
        name: name,
        branch: branch,
        year: year,
        division: div,
        roll: roll
    };

    sendDataToBackend(data).then(success => {
        if (!success) {
            console.warn("⚠️ Backend call failed, but continuing with local login");
        }

        const store = getStore();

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

async function sendDataToBackend(data) {
    console.log("🚀 Sending data to backend:", data);
    
    try {
        const response = await fetch("http://127.0.0.1:5000/login", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        console.log("✅ Response status:", response.status);
        console
```


## License: MIT
https://github.com/zacmuturi45/real-estate-platform/blob/3f8799e3e36ef07572ffc85f63308a6a58e28241/frontend/src/Components/SignIn.js

```
✅ **Backend running on http://127.0.0.1:5000**

Here's your **FINAL corrected JavaScript code**:

```javascript
function handleStudentLogin(e) {
    e.preventDefault();

    const name = document.getElementById('student-name').value.trim();
    const branch = document.getElementById('student-branch').value;
    const year = document.getElementById('student-year').value;
    const div = document.getElementById('student-div').value;
    const roll = document.getElementById('student-roll').value;

    if (!name || !branch || !year || !div || !roll) {
        showError('student-login-error', 'Please fill in all fields.');
        return;
    }

    const data = {
        name: name,
        branch: branch,
        year: year,
        division: div,
        roll: roll
    };

    sendDataToBackend(data).then(success => {
        if (!success) {
            console.warn("⚠️ Backend call failed, but continuing with local login");
        }

        const store = getStore();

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

async function sendDataToBackend(data) {
    console.log("🚀 Sending data to backend:", data);
    
    try {
        const response = await fetch("http://127.0.0.1:5000/login", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        console.log("✅ Response status:", response.status);
        console
```


## License: MIT
https://github.com/zacmuturi45/real-estate-platform/blob/3f8799e3e36ef07572ffc85f63308a6a58e28241/frontend/src/Components/SignIn.js

```
✅ **Backend running on http://127.0.0.1:5000**

Here's your **FINAL corrected JavaScript code**:

```javascript
function handleStudentLogin(e) {
    e.preventDefault();

    const name = document.getElementById('student-name').value.trim();
    const branch = document.getElementById('student-branch').value;
    const year = document.getElementById('student-year').value;
    const div = document.getElementById('student-div').value;
    const roll = document.getElementById('student-roll').value;

    if (!name || !branch || !year || !div || !roll) {
        showError('student-login-error', 'Please fill in all fields.');
        return;
    }

    const data = {
        name: name,
        branch: branch,
        year: year,
        division: div,
        roll: roll
    };

    sendDataToBackend(data).then(success => {
        if (!success) {
            console.warn("⚠️ Backend call failed, but continuing with local login");
        }

        const store = getStore();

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

async function sendDataToBackend(data) {
    console.log("🚀 Sending data to backend:", data);
    
    try {
        const response = await fetch("http://127.0.0.1:5000/login", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        console.log("✅ Response status:", response.status);
        console
```


## License: MIT
https://github.com/zacmuturi45/real-estate-platform/blob/3f8799e3e36ef07572ffc85f63308a6a58e28241/frontend/src/Components/SignIn.js

```
✅ **Backend running on http://127.0.0.1:5000**

Here's your **FINAL corrected JavaScript code**:

```javascript
function handleStudentLogin(e) {
    e.preventDefault();

    const name = document.getElementById('student-name').value.trim();
    const branch = document.getElementById('student-branch').value;
    const year = document.getElementById('student-year').value;
    const div = document.getElementById('student-div').value;
    const roll = document.getElementById('student-roll').value;

    if (!name || !branch || !year || !div || !roll) {
        showError('student-login-error', 'Please fill in all fields.');
        return;
    }

    const data = {
        name: name,
        branch: branch,
        year: year,
        division: div,
        roll: roll
    };

    sendDataToBackend(data).then(success => {
        if (!success) {
            console.warn("⚠️ Backend call failed, but continuing with local login");
        }

        const store = getStore();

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

async function sendDataToBackend(data) {
    console.log("🚀 Sending data to backend:", data);
    
    try {
        const response = await fetch("http://127.0.0.1:5000/login", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        console.log("✅ Response status:", response.status);
        console
```

