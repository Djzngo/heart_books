const updateRating = document.getElementById("updateRating");
const ratingForm = document.getElementById("ratingUpdateForm");

/**
 * Update user's rating on selected book functionality
 *
 * - Updates ratings.rating with updates choice.
 */

updateRating.addEventListener("click", (e) => {
  let ratingId = e.target.getAttribute("rating_id");
  ratingForm.setAttribute("action", `edit_rating/${ratingId}`);
});
