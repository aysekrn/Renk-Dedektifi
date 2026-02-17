MAIN_STYLE = """
    QWidget {
        font-family: 'Segoe UI', sans-serif;
    }

    QMainWindow, QWidget#MainWidget {
        background-color: #F0F4F8; /* Yumuşak bulut mavisi/gri */
    }
    
    QLabel#Title {
        font-size: 28px;
        font-weight: bold;
        color: #2C3E50;
        background-color: #FFFFFF;
        border-radius: 20px;
        padding: 15px;
        margin-bottom: 10px;
    }
    
    QLabel#Question {
        font-size: 24px;
        font-weight: bold;
        color: #4A90E2;
        background-color: white;
        border-radius: 15px;
        padding: 20px;
        border: 2px dashed #4A90E2;
    }
    
    QLabel#Status {
        font-size: 15px;
        font-weight: bold;
        color: #7F8C8D;
        padding: 5px;
    }
    
    QLabel#VideoScreen {
        border: 6px solid #FFFFFF;
        border-radius: 25px;
        background-color: #000000;
    }
    
    QPushButton#PrimaryBtn {
        background-color: #FF6B6B; /* Canlı mercan */
        color: white;
        border-radius: 30px;
        font-weight: bold;
        font-size: 20px;
        border-bottom: 5px solid #EE5253;
    }
    
    QPushButton#PrimaryBtn:hover {
        background-color: #FF7675;
        margin-top: 2px;
        border-bottom: 3px solid #EE5253;
    }
    
    QPushButton#ControlBtn {
        background-color: #1DD1A1; /* Turkuaz yeşil */
        color: white;
        border-radius: 15px;
        font-weight: bold;
        font-size: 14px;
        border-bottom: 3px solid #10AC84;
    }
    
    QPushButton#ControlBtn:hover {
        background-color: #10AC84;
    }

    QProgressBar#GameProgress {
        border: 2px solid #D1D8E0;
        border-radius: 12px;
        background-color: #FFFFFF;
        text-align: center;
        height: 30px;
        font-weight: bold;
        color: #2C3E50;
    }
    
    QProgressBar#GameProgress::chunk {
        background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #FDCB6E, stop:1 #FFAD60);
        border-radius: 10px;
    }

    QLabel#ScoreLabel {
        background-color: #FFFFFF;
        border-radius: 10px;
        padding: 8px;
        font-weight: bold;
        color: #576574;
    }
"""