
function copyText() {
    var copyText = document.getElementById("output");
    if (copyText.value === "") {
        alert('Nothing to copy here')
    } else {
        copyText.select();
        copyText.setSelectionRange(0, 99999); /*For mobile devices*/

        document.execCommand("copy");
        alert("Text Copied to clipboard 🚀");
    }
}

function clearTextarea() {
            var textarea = document.getElementById("output");
            textarea.value = "";
        }

function displayFileName(input) {
    var selectedFileName = document.getElementById("selectedFileName");
    if (input.files.length > 0) {
        selectedFileName.textContent = "Selected File: " + input.files[0].name;
    } else {
        selectedFileName.textContent = ""; // Clear the text if no file is selected
    }
}

