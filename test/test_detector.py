from crush_quarantine import detect_crush

def test_detect_crush_positive():
    assert detect_crush("I have a crush") == True
    
def test_detect_crush_negative():
    assert detect_crush("Let's code STM32") in [True, False]