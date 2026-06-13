const blockedUsers = ['john@example.com']; // Add blocked users here

function handleLogin(event) {
    event.preventDefault();
    
    const email = document.getElementById('email').value;
    if (blockedUsers.includes(email)) {
        alert("Your account has been blocked. Please contact admin.");
    } else {
        // Proceed with login
        alert("Login successful!");
        window.location.href = determineRedirectPage(email);
    }
}

function determineRedirectPage(email) {
    // Logic to redirect users based on their role (Admin, Donor, Buyer)
    if (email === 'admin@example.com') {
        return 'admin-dashboard.html';
    } else if (email === 'donor@example.com') {
        return 'donor-dashboard.html';
    } else {
        return 'buyer-dashboard.html';
    }
}
