// static/js/admin.js

document.addEventListener('DOMContentLoaded', () => {
    const addCakeForm = document.getElementById('add-cake-form');
    const cakeNameInput = document.getElementById('cake-name');
    const cakePriceInput = document.getElementById('cake-price');
    const cakeImageUrlInput = document.getElementById('cake-image-url');
    const cakeDescriptionInput = document.getElementById('cake-description');
    const cakeFlavorsInput = document.getElementById('cake-flavors');
    const cakeFondantsInput = document.getElementById('cake-fondants');
    const cakeFillingsInput = document.getElementById('cake-fillings');

    addCakeForm.addEventListener('submit', addCake);

    // This function will now require a token to be sent
    async function addCake(event) {
        event.preventDefault();
        
        // Get the token from local storage
        const token = localStorage.getItem('access_token');
        if (!token) {
            alert("You must be logged in to add a cake.");
            return;
        }

        const newCake = {
            name: cakeNameInput.value,
            price: parseFloat(cakePriceInput.value),
            image_url: cakeImageUrlInput.value,
            description: cakeDescriptionInput.value,
            flavors: cakeFlavorsInput.value,
            fondants: cakeFondantsInput.value,
            fillings: cakeFillingsInput.value,
        };

        try {
            const response = await fetch('http://127.0.0.1:8000/cakes/', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'Authorization': `Bearer ${token}` // <-- Add the token here
                },
                body: JSON.stringify(newCake)
            });

            if (response.ok) {
                const data = await response.json();
                console.log("Cake added successfully:", data);
                alert('Cake added successfully!');
                // Clear the form
                addCakeForm.reset();
            } else {
                const error = await response.json();
                console.error("Failed to add cake:", error.detail);
                alert(`Failed to add cake: ${error.detail}`);
            }
        } catch (error) {
            console.error('Error adding cake:', error);
            alert('An error occurred. Please try again.');
        }
    }
});