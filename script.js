document.querySelector('#uploadButton').addEventListener('change', (e) => {
    const file = e.target.files[0];
    if (file.size > 10 * 1024 * 1024) {
        compressImage(file); // Compress large image
    } else {
        uploadImage(file);
    }
});

function compressImage(file) {
    const reader = new FileReader();
    reader.onload = (event) => {
        const img = new Image();
        img.src = event.target.result;
        img.onload = () => {
            const canvas = document.createElement('canvas');
            const ctx = canvas.getContext('2d');
            canvas.width = img.width * 0.7; // Reduce size by 30%
            canvas.height = img.height * 0.7;
            ctx.drawImage(img, 0, 0, canvas.width, canvas.height);
            canvas.toBlob((blob) => {
                uploadImage(blob);
            }, 'image/jpeg', 0.8); // JPEG quality 80%
        };
    };
    reader.readAsDataURL(file);
}

function uploadImage(imageData) {
    console.log('Uploading image:', imageData);
    // Simulate API upload logic
}
