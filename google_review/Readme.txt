1. How to install 

1-1 unzip google_review.zip to a directory, e.g. c:\google_review
1-2 create python virtual environment e.g. python -m venv google_review_venv
1-3 open windows terminal then type .\google_review_venv\Scripts\activate to activate the virtual environment
1-4 The google_review\Driver\chromedriver.exe is for 134.0.6998.35, it is verified working with chrome Version 134.0.6998.36 (Official Build) (64-bit). if the included chromedriver.exe did not work for your system, you can download relevant version for your system from this link: https://googlechromelabs.github.io/chrome-for-testing/
1-5 ensure google_review\Driver\chromedriver.exe major version matches your chrome version e.g. 134.0.6998.35 matches 134.0.6998.36 
1-6 type pip install -r requirements.txt to install required module and library


2. How to run the program
2-1 open windows terminal then type .\google_review_venv\Scripts\activate to activate the virtual environment
2-2 type python3 app.py to run the program
2-3 if you want ot add more parks to the list just revise list # List array with national park names
    national_parks = ["Yosemite National Park", "Yellowstone National Park"]  to add more parks. 


3. sample output:

(google_review_venv) PS E:\google_review> python .\app.py
Starting...

DevTools listening on ws://127.0.0.1:54478/devtools/browser/8c575145-5de0-4877-82a8-67ba75cb699a
getting records from https://www.google.com/maps/search/Yosemite+National+Park+reviews/
scrolling...
scrolling 1 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 2 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 3 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 4 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 5 times
Created TensorFlow Lite XNNPACK delegate for CPU.
Attempting to use a delegate that only supports static-sized tensors with a graph that has dynamic-sized tensors (tensor#-1 is a dynamic-sized tensor).
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 6 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 7 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 8 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 9 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 10 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 11 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 12 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 13 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 14 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 15 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 16 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 17 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 18 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 19 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 20 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 21 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 22 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 23 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 24 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 25 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 26 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 27 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 28 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 29 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 30 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 31 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 32 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 33 times
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 34 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 35 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 36 times
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
Getting data...
360 records scraped for  https://www.google.com/maps/search/Yosemite+National+Park+reviews/
Writing to Excel...
Done!
getting records from https://www.google.com/maps/search/Yellowstone+National+Park+reviews/
scrolling...
scrolling 1 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 2 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 3 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 4 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 5 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 6 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 7 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 8 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 9 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 10 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 11 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 12 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 13 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 14 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 15 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 16 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 17 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 18 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 19 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 20 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 21 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 22 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 23 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 24 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 25 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 26 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 27 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 28 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 29 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 30 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 31 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 32 times
Error finding 'More' buttons: Message:

Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 33 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 34 times
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 35 times
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
scrolling 36 times
Clicked a 'More' button
Clicked a 'More' button
Completed checking 'More' buttons, continuing with the rest of the code.
Getting data...
360 records scraped for  https://www.google.com/maps/search/Yellowstone+National+Park+reviews/
Writing to Excel...
Done!
Completed processing all URLs.
(google_review_venv) PS E:\google_review>