const editButtons = document.getElementsByClassName("btn-edit");
const commentText = document.getElementById("id_body");
const CommentForm = document.getElementById("commentForm");
const submitButton = document.getElementById("submitButton");

/**
 * Edit button(s) functionality
 *
 * - Populates comment textbox to be edited.
 * - Updates submitButton text to "Update".
 */

for (let button of editButtons) {
  button.addEventListener("click", (e) => {
    let commentId = e.target.getAttribute("comment_id");
    let commentContent = document.getElementById(
      `comment${commentId}`,
    ).innerText;
    commentText.value = commentContent;
    submitButton.innerText = "Update";
    CommentForm.setAttribute("action", `edit_comment/${commentId}`);
  });
}
