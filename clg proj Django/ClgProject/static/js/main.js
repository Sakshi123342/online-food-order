

var swiper = new Swiper(".mySwiper", {
    // gap between slides
    loop: true,         // makes it infinite
    navigation: {
        nextEl: "#next",
        prevEl: "#prev",
    },
});

const cartIcon = document.querySelector('.cart-icon');
const cartTab = document.querySelector('.cart-tab');
const closeBtn = document.querySelector('.close-btn');
const cardList = document.querySelector('.card-list');
const cartList = document.querySelector('.cart-list');
const cartTotal = document.querySelector('.cart-total');
const cartValue = document.querySelector('.cart-value');

let productList = [];
let cart = [];

// Open/Close cart
cartIcon.addEventListener('click', () => cartTab.classList.add('cart-tab-active'));
closeBtn.addEventListener('click', () => cartTab.classList.remove('cart-tab-active'));

// Fetch products
fetch('/static/product.json')
    .then(res => res.json())
    .then(data => {
        productList = data;
        showProducts();
    })
    .catch(err => console.error("JSON load error:", err));

// Show products
function showProducts() {
    cardList.innerHTML = '';
    productList.forEach(product => {
        const card = document.createElement('div');
        card.classList.add('order-card');
        card.innerHTML = `
            <div class="card-image"><img src="/static/${product.image}" alt="${product.name}"></div>
            <h4>${product.name}</h4>
            <h4>₹${product.price}</h4>
            <a href="#"  class="add-btn">Add to cart</a>
          
        `;
        // <button class="add-btn">Add to cart</button>
        card.querySelector('.add-btn').addEventListener('click', e => {
            e.preventDefault();
            //change
            // if (!isUserLoggedIn) {
            //     alert("Please login first to add items to cart");
            //     window.location.href = "/login/";   // apna login URL
            //     return;
            // }
            
            addToCart(product);
        });
        cardList.appendChild(card);
    });
}


// Add to cart function
function addToCart(product) {
    // Check duplicate
    if (cart.some(item => item.id === product.id)) {
        alert("This item already selected!");
        return; // stop
    }

    // Add new item
    cart.push({ ...product, qty: 1, price: parseFloat(product.price) });
    renderCart();
}

// Render cart
function renderCart() {
    cartList.innerHTML = '';
    cart.forEach((item, index) => {
        const div = document.createElement('div');
        div.classList.add('item');
        div.innerHTML = `
            <div class="item-image"><img src="/static/${item.image}" alt="${item.name}"></div>
            <div>
                <h4>${item.name}</h4>
                <h4 class="item-total">₹${(item.price * item.qty).toFixed(2)}</h4>
            </div>
            <div class="flex">
                <a href="#" class="minus">-</a>
                <h4 class="quantity-value">${item.qty}</h4>
                <a href="#" class="plus">+</a>
            </div>
        `;

        // Plus / Minus buttons
        div.querySelector('.plus').addEventListener('click', e => {
            e.preventDefault();
            item.qty++;
            renderCart();
        });

        div.querySelector('.minus').addEventListener('click', e => {
            e.preventDefault();
            if (item.qty > 1) item.qty--;
            else cart.splice(index, 1);
            renderCart();
        });

        cartList.appendChild(div);
    });

    updateTotals();
}
function updateTotals() {
    let total = 0;
    let qty = 0;

    cart.forEach(item => {
        total += item.price * item.qty;
        qty += item.qty;
    });

    cartTotal.innerText = `₹${total.toFixed(2)}`;
    cartValue.innerText = qty;  // Quantity update here!
}


