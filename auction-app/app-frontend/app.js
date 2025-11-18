document.addEventListener('DOMContentLoaded', () => {
    const productSelect = document.getElementById('product-select');
    const bidsContainer = document.getElementById('bids-container');

    fetch(`http://auctionappapim3.azure-api.net/api/products`)
        .then(response => response.json())
        .then(products => {
            products.forEach(product => {
                const option = document.createElement('option');
                option.value = product.id;
                option.text = product.name; // Assuming each product object includes a 'name' property
                productSelect.appendChild(option);
            });
        });

    productSelect.addEventListener('change', event => {
        const productId = event.target.value;
        if (productId) {
            fetch(`http://auctionappapim3.azure-api.net/api/products/${productId}/bids`)
                .then(response => response.json())
                .then(bids => {
                    bidsContainer.innerHTML = ''; // Clear previous results
                    if (bids && Object.keys(bids).length > 0) {
                        bids.forEach(bid => {
                            const bidElement = document.createElement('div');
                            bidElement.innerText = `userId ${bid.user_id}: $${bid.amount}`;
                            bidsContainer.appendChild(bidElement);
                        });
                    } else {
                        bidsContainer.innerHTML = '<em>No bids yet.</em>';
                    }
                });
        } else {
            bidsContainer.innerHTML = '<em>Please select a product.</em>';
        }
    });
});
