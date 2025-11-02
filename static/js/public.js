// static/js/public.js

// 1. VARIABLE DECLARATIONS
const cakesContainer = document.getElementById('cakes-container');
const cartItemsList = document.getElementById('cart-items');
const cartTotalPriceSpan = document.getElementById('cart-total-price');
const checkoutBtn = document.getElementById('checkout-btn');

// Modal variables
const specModal = document.getElementById('spec-modal');
const closeBtn = document.querySelector('.close-btn');
const modalCakeInfo = document.getElementById('modal-cake-info');
const specInput = document.getElementById('spec-input');
const addToCartFinalBtn = document.getElementById('add-to-cart-final-btn');

let cart = [];
let selectedCake = null;

// 2. ALL FUNCTIONS

async function fetchCakes() {
    try {
        const response = await fetch('http://127.0.0.1:8000/cakes');
        const cakes = await response.json();
        renderCakes(cakes);
    } catch (error) {
        console.error('Error fetching cakes:', error);
    }
}

function renderCakes(cakes) {
    cakesContainer.innerHTML = '';
    cakes.forEach(cake => {
        const cakeCard = document.createElement('div');
        cakeCard.classList.add('cake-card');
        cakeCard.innerHTML = `
            <div>
                <h3>${cake.name}</h3>
                <p>Price: $${cake.price}</p>
                <p>${cake.description || ''}</p>
            </div>
            <div>
                <button class="add-to-cart-btn" 
                    data-id="${cake.id}" 
                    data-name="${cake.name}" 
                    data-price="${cake.price}" 
                    data-flavors="${cake.flavors}"
                    data-fondants="${cake.fondants}"
                    data-fillings="${cake.fillings}">
                    Add to Cart
                </button>
            </div>
        `;
        cakesContainer.appendChild(cakeCard);
    });

    document.querySelectorAll('.add-to-cart-btn').forEach(button => {
        button.addEventListener('click', openModal);
    });
}

function addToCart(cakeId, cakeName, cakePrice, specifications = '') {
    const existingItem = cart.find(item => item.cake_id === cakeId);
    if (existingItem) {
        existingItem.quantity += 1;
        if (specifications) {
            if (existingItem.specifications) {
                existingItem.specifications += `\n- ${specifications}`;
            } else {
                existingItem.specifications = `- ${specifications}`;
            }
        }
    } else {
        cart.push({
            cake_id: cakeId,
            name: cakeName,
            price: cakePrice,
            quantity: 1,
            specifications: specifications ? `- ${specifications}` : ''
        });
    }
    renderCart();
}

function renderCart() {
    cartItemsList.innerHTML = '';
    let total = 0;
    cart.forEach(item => {
        const cartItem = document.createElement('li');
        cartItem.classList.add('cart-item');
        cartItem.setAttribute('data-id', item.cake_id);
        cartItem.innerHTML = `
            ${item.quantity}x ${item.name} - $${(item.quantity * item.price).toFixed(2)}
            ${item.specifications ? `<br><small>${item.specifications}</small>` : ''}
            <button class="cart-btn decrease-btn">-</button>
            <button class="cart-btn increase-btn">+</button>
        `;
        cartItemsList.appendChild(cartItem);
        total += item.quantity * item.price;
    });
    cartTotalPriceSpan.textContent = total.toFixed(2);
    document.querySelectorAll('.increase-btn').forEach(button => {
        button.addEventListener('click', increaseQuantity);
    });
    document.querySelectorAll('.decrease-btn').forEach(button => {
        button.addEventListener('click', decreaseQuantity);
    });
}

function increaseQuantity(event) {
    const cakeId = parseInt(event.target.closest('li').dataset.id);
    const existingItem = cart.find(item => item.cake_id === cakeId);
    if (existingItem) {
        existingItem.quantity += 1;
    }
    renderCart();
}

function decreaseQuantity(event) {
    const cakeId = parseInt(event.target.closest('li').dataset.id);
    const existingItem = cart.find(item => item.cake_id === cakeId);
    if (existingItem) {
        existingItem.quantity -= 1;
        if (existingItem.quantity <= 0) {
            cart = cart.filter(item => item.cake_id !== cakeId);
        }
    }
    renderCart();
}

async function checkout() {
    if (cart.length === 0) {
        alert("Your cart is empty!");
        return;
    }

    let hasSpecifications = cart.some(item => item.specifications);

    // pop-up for additional charges warning
    if (hasSpecifications) {
        const warningMessage = "Please be aware that modifications to your order may incur additional charges, which will be finalized with you before your order is confirmed.";
        if (!confirm(warningMessage)) {
            // User clicked "Cancel" on the warning, so we stop the checkout process
            return;
        }
    }

    // // The confirmation message
    // let confirmationMessage = "Are you sure you want to proceed with your order?\n\n";

    // cart.forEach(item => {
    //     confirmationMessage += `- ${item.quantity}x ${item.name} ($${(item.quantity * item.price).toFixed(2)})\n`;
    //     if (item.specifications) {
    //         confirmationMessage += `  Modifications: ${item.specifications}\n`;
    //         hasSpecifications = true;
    //     }
    // });

    // const total = cart.reduce((sum, item) => sum + item.price * item.quantity, 0);
    // confirmationMessage += `\nTotal: $${total.toFixed(2)}`;

    // // Display the confirmation pop-up
    // if (!confirm(confirmationMessage)) {
    //     // User clicked "Cancel" so we stop the checkout process
    //     return;
    // }
    

    const cartData = {
        items: cart.map(item => ({
            cake_id: item.cake_id,
            quantity: item.quantity,
            specifications: item.specifications || null
        }))
    };
    try {
        const response = await fetch('http://127.0.0.1:8000/checkout/whatsapp', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(cartData)
        });
        const result = await response.json();
        if (response.ok) {
            window.location.href = result.whatsapp_url;
        } else {
            console.error('Checkout failed:', result);
            alert('Checkout failed. Please try again.');
        }
    } catch (error) {
        console.error('Error during checkout:', error);
        alert('An error occurred. Please check the console.');
    }
}

function openModal(event) {
    const cakeId = event.target.dataset.id;
    selectedCake = {
        id: parseInt(cakeId),
        name: event.target.dataset.name,
        price: parseFloat(event.target.dataset.price),
        flavors: event.target.dataset.flavors.split(','),
        fondants: event.target.dataset.fondants.split(','),
        fillings: event.target.dataset.fillings.split(',')
    };
    modalCakeInfo.innerHTML = `
        <h3>${selectedCake.name}</h3>
        <p>Price: $${selectedCake.price.toFixed(2)}</p>
    `;

    renderVariations(selectedCake.flavors, 'flavor-select');
    renderVariations(selectedCake.fondants, 'fondant-select');
    renderVariations(selectedCake.fillings, 'filling-select');

    specModal.style.display = 'block';
}

function renderVariations(options, elementId) {
    const selectElement = document.getElementById(elementId);
    if (selectElement) {
        selectElement.innerHTML = '';
        options.forEach(option => {
            const trimmedOption = option.trim();
            if (trimmedOption) {
                const optionElement = document.createElement('option');
                optionElement.value = trimmedOption;
                optionElement.textContent = trimmedOption;
                selectElement.appendChild(optionElement);
            }
        });
    }
}

// 3. ALL EVENT LISTENERS
document.addEventListener('DOMContentLoaded', () => {
    fetchCakes();
    closeBtn.addEventListener('click', () => {
        specModal.style.display = 'none';
    });
    window.onclick = function(event) {
        if (event.target === specModal) {
            specModal.style.display = 'none';
        }
    };
    addToCartFinalBtn.addEventListener('click', () => {
        if (selectedCake) {
            const specifications = document.getElementById('spec-input').value.trim();
            const selectedFlavor = document.getElementById('flavor-select').value;
            const selectedFondant = document.getElementById('fondant-select').value;
            const selectedFilling = document.getElementById('filling-select').value;

            
            addToCart(
                selectedCake.id, 
                selectedCake.name, 
                selectedCake.price, 
                specifications,
                selectedFlavor,
                selectedFondant,
                selectedFilling
            );
            specModal.style.display = 'none';
            specInput.value = '';
            selectedCake = null;
        }
    });
    checkoutBtn.addEventListener('click', checkout);
});