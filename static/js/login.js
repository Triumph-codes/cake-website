document.addEventListener('DOMContentLoaded', () => {
    const loginForm = document.getElementById('login-form');
    const usernameInput = document.getElementById('username');
    const passwordInput = document.getElementById('password');
    const loginMessage = document.getElementById('login-message');

    loginForm.addEventListener('submit', async (event) => {
        event.preventDefault();

        const username = usernameInput.value;
        const password = passwordInput.value;

        // Use URLSearchParams for x-www-form-urlencoded content type
        const formData = new URLSearchParams();
        formData.append('username', username);
        formData.append('password', password);

        try {
            const response = await fetch('http://127.0.0.1:8000/users/token', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/x-www-form-urlencoded'
                },
                body: formData
            });

            if (response.ok) {
                const data = await response.json();
                // Store the access token in local storage
                localStorage.setItem('access_token', data.access_token);
                loginMessage.textContent = 'Login successful!';
                loginMessage.style.color = 'green';
                
                // Redirect to the admin page
                window.location.href = 'admin.html';
            } else {
                const error = await response.json();
                loginMessage.textContent = `Login failed: ${error.detail}`;
                loginMessage.style.color = 'red';
            }
        } catch (error) {
            loginMessage.textContent = `An error occurred: ${error.message}`;
            loginMessage.style.color = 'red';
            console.error('Login error:', error);
        }
    });
});