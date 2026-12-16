# SnapInventory

Turn a photograph into a checked inventory list you can download. In this three-hour introductory lab for BS Artificial Intelligence at SEECS, NUST, you wire a pretrained object detector into a Python web app, test your code, and deploy it online.

**[Open the lab handout (`LAB.md`) →](LAB.md)**

Everything runs in your browser with GitHub Codespaces and deploys to Streamlit Community Cloud—no local setup, webcam, API key, or paid plan is required. The pretrained model and sample photos are included.

![SnapInventory detecting office equipment such as chairs, monitors, a keyboard, books, and a potted plant in the main sample photo.](docs/completed-example.png)

---

## Project submission

*Students: complete this section after deploying your app (see Section 7 of `LAB.md`). Answer the three questions in your own words (1–2 lines each) without using AI tools.*

- **Live app:** *https://snapinventory2.streamlit.app/*

### Confidence threshold experiment

1. **Using the `Office equipment` sample photo, choose two confidence settings that produce different inventory results. What settings did you choose, and how did the detected objects and their counts change?**
   *I tested 35%, 45% and 75% on the Office equipment photo. At 35% it found 10 objects in 5 categories, at 45% only 1 TV, and at 75% nothing.*

2. **Which function you implemented controls this behaviour, and how does it decide which detections to keep?**
   *filter_predictions(predictions, threshold) controls this. It keeps only detections whose confidence is greater than or equal to the threshold.*

3. **In a real warehouse, store, or lab inventory system, what practical problem could happen if this threshold were set too low or too high?**
   *A threshold that is too low lets in wrong detections and inflates the counts. One that is too high misses real objects and leaves the inventory incomplete.*
