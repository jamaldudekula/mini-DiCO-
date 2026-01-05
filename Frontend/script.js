
async function generateCaption() {
  const input = document.getElementById("imageInput");
  const preview = document.getElementById("previewImage");
  const loading = document.getElementById("loading");
  const result = document.getElementById("result");

  if (!input.files.length) {
    alert("Please upload an image");
    return;
  }

  const file = input.files[0];
  preview.src = URL.createObjectURL(file);
  preview.style.display = "block";

  loading.style.display = "block";
  result.innerText = "";

  const formData = new FormData();
  formData.append("file", file);

  try {
    const response = await fetch("http://127.0.0.1:8000/caption", {
      method: "POST",
      body: formData
    });

    const data = await response.json();
    result.innerText = "📌 " + data.caption;
  } catch (error) {
    result.innerText = "❌ Error generating caption";
  }

  loading.style.display = "none";
}
