const editButtons = document.getElementsByClassName("btn-edit");
const commentText = document.getElementById("id_body");
const CommentForm = document.getElementById("commentForm");
const submitButton = document.getElementById("submitButton");
const commentSection = document.getElementById("commentSection");
const btnPostCollapse = document.getElementById("btnPostCollapse");

/**
 * Edit button(s) functionality
 *
 * - Populates comment textbox to be edited.
 * - Updates submitButton text to "Update".
 */

for (let button of editButtons) {
  button.addEventListener("click", (e) => {
    // Scrolls comment box into view, and applies show class to collapsed comment section
    commentSection.classList.add("show");
    btnPostCollapse.scrollIntoView({ behavior: "smooth", block: "start" });
    let commentId = e.target.getAttribute("comment_id");
    let commentContent = document.getElementById(
      `comment${commentId}`,
    ).innerText;
    commentText.value = commentContent;
    submitButton.innerText = "Update";
    commentForm.setAttribute("action", `edit_comment/${commentId}`);
  });
}
