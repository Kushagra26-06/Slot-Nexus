// Main JavaScript file for SlotWise

// Close modal when clicking outside
window.onclick = function(event) {
    const modal = document.getElementById('addVehicleModal');
    const bookModal = document.getElementById('bookSlotModal');
    
    if (event.target == modal) {
        modal.style.display = 'none';
    }
    if (event.target == bookModal) {
        bookModal.style.display = 'none';
    }
}
