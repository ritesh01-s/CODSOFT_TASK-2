

const profileIcon = document.getElementById("profileIcon");

const profileDropdown = document.querySelector(".profile-dropdown");

// Open/Close when clicking profile icon
profileIcon.addEventListener("click", function (e) {

    e.stopPropagation();

    profileDropdown.classList.toggle("show");

});

// Close when clicking anywhere else
document.addEventListener("click", function () {

    profileDropdown.classList.remove("show");

});

// Prevent closing when clicking inside dropdown
profileDropdown.addEventListener("click", function (e) {

    e.stopPropagation();

});



/*const card = document.querySelector(".content-box");*/

function changePage(id){

    const current = document.querySelector(".page.active");

    if(current.id === id) return;

    current.classList.remove("active");

    const next = document.getElementById(id);

    next.classList.add("active");

}

/*window.onload = function(){

    const active = document.querySelector(".page.active");

    card.style.height = active.scrollHeight + 80 + "px";

};*/

/*const input=document.getElementById("fileInput");
const button=document.getElementById("chooseBtn");

button.onclick=()=>input.click();

input.onchange=function(){

    const file=this.files[0];

    if(!file) return;

    document.getElementById("previewCard").style.display="block";

    document.getElementById("fileName").innerHTML=file.name;

    document.getElementById("fileSize").innerHTML=
    (file.size/1024/1024).toFixed(2)+" MB";

    document.getElementById("fileType").innerHTML=file.type;

    document.getElementById("fileDate").innerHTML=
    new Date(file.lastModified).toLocaleDateString();
}
document.querySelector(".preview-btn").addEventListener("click", function () {
    
    const file = document.getElementById("fileInput").files[0];

    if (!file) {
        alert("Please select a file first.");
        return;
    }


    if (file.type.startsWith("image/")) {

        const reader = new FileReader();

        reader.onload = function(e) {

            document.getElementById("previewImage").src = e.target.result;

            document.getElementById("previewContainer").style.display = "block";
        };

        reader.readAsDataURL(file);

    } else {

        alert("Preview is available only for image files in this demo.");

    }
    document.getElementById("uploadBtn").style.display = "block";

});
document.getElementById("uploadBtn").addEventListener("click", function () {

   // document.getElementById("progressSection").style.display = "block";

    let progress = 0;

    const interval = setInterval(function () {

        progress += 5;

      //  document.getElementById("progressBar").value = progress;

     //   document.getElementById("progressText").innerHTML = progress + "%";

        if (progress >= 100) {

            clearInterval(interval);

            alert("✅ File Uploaded Successfully!");

        }

    }, 150);

});*/
/*const input = document.getElementById("fileInput");
const chooseBtn = document.getElementById("chooseBtn");
const uploadBtn = document.getElementById("uploadBtn");

chooseBtn.onclick = () => input.click();

input.onchange = function () {

    const file = this.files[0];

    if (!file) return;

    document.getElementById("previewCard").style.display = "block";

    document.getElementById("fileName").innerHTML = file.name;

    document.getElementById("fileSize").innerHTML =
        (file.size / 1024 / 1024).toFixed(2) + " MB";

    document.getElementById("fileType").innerHTML = file.type;

    document.getElementById("fileDate").innerHTML =
        new Date(file.lastModified).toLocaleDateString();

    uploadBtn.style.display = "inline-block";
};*/

const input=document.getElementById("fileInput");

const chooseBtn=document.getElementById("chooseBtn");

const uploadArea=document.getElementById("uploadArea");

const fileInfo=document.getElementById("fileInfo");

const uploadBtn=document.getElementById("uploadBtn");

/*const changeBtn = document.getElementById("changeFileBtn");*/

function formatFileSize(bytes){

    if(bytes < 1024){

        return bytes + " Bytes";

    }

    if(bytes < 1024 * 1024){

        return (bytes / 1024).toFixed(2) + " KB";

    }

    if(bytes < 1024 * 1024 * 1024){

        return (bytes / (1024 * 1024)).toFixed(2) + " MB";

    }

    return (bytes / (1024 * 1024 * 1024)).toFixed(2) + " GB";

}

chooseBtn.onclick=()=>input.click();

uploadArea.addEventListener("click", function(e){

    // If the user clicked the Choose File button,
    // let its own onclick handle it.
    if(e.target.id !== "chooseBtn"){

        input.click();

    }

});


input.onchange = function(){

    const file = this.files[0];

    if(!file) return;

    // Hide the upload area after a file is selected
    uploadArea.style.display = "none";

    // Show file information section
    fileInfo.style.display = "block";

    // Show Upload button
    uploadBtn.style.display = "inline-flex";

    // "Choose Another File" button,
    //changeBtn.style.display = "inline-flex"; 

    // Display file name
    document.getElementById("fileName").innerHTML = file.name;

    // Display formatted file size
    document.getElementById("fileSize").innerHTML =
        formatFileSize(file.size);

}
/*changeBtn.onclick = function(){

    uploadArea.style.display = "flex";

    fileInfo.style.display = "none";

    uploadBtn.style.display = "none";

    changeBtn.style.display = "none";

    input.value = "";

}*/
// Drag Over
uploadArea.addEventListener("dragover", function(e){

    e.preventDefault();

    uploadArea.classList.add("dragging");

});

// Drag Leave
uploadArea.addEventListener("dragleave", function(){

    uploadArea.classList.remove("dragging");

});

// Drop File
uploadArea.addEventListener("drop", function(e){

    e.preventDefault();

    uploadArea.classList.remove("dragging");

    const files = e.dataTransfer.files;

    if(files.length){

        input.files = files;

        input.dispatchEvent(new Event("change"));

    }

});

window.onload = function () {

    const params = new URLSearchParams(window.location.search);

    const page = params.get("page");

    if (page) {

        changePage(page);

    }

};
window.onload = function(){

    if(window.initialPage){

        changePage(window.initialPage);

    }

};
