import warnings
import functools
import pyttsx3


def deprecated(func):
    """This is a decorator which can be used to mark functions
    as deprecated. It will result in a warning being emitted
    when the function is used."""
    @functools.wraps(func)
    def new_func(*args, **kwargs):
        warnings.simplefilter('always', DeprecationWarning)  # turn off filter
        warnings.warn(f"Call to deprecated function {func.__name__}.",
                      category=DeprecationWarning,
                      stacklevel=2)
        warnings.simplefilter('default', DeprecationWarning)  # reset filter
        return func(*args, **kwargs)
    return new_func


class TextToSpeech:
    """Class để quản lý text-to-speech cho ứng dụng"""
    
    def __init__(self):
        self.voice_id = None
        self.rate = 150
        self.volume = 0.8
        self._setup_voice()
    
    def _setup_voice(self):
        """Thiết lập giọng nói một lần"""
        try:
            temp_engine = pyttsx3.init()
            voices = temp_engine.getProperty('voices')
            if voices:
                # Chọn giọng nữ nếu có
                for voice in voices:
                    if 'female' in voice.name.lower() or 'zira' in voice.name.lower():
                        self.voice_id = voice.id
                        break
            temp_engine.stop()
        except Exception as e:
            print(f"Lỗi khi thiết lập giọng nói: {e}")
    
    def speak(self, text):
        """Đọc văn bản - tạo engine mới mỗi lần"""
        try:
            # Tạo engine mới
            engine = pyttsx3.init()
            
            # Thiết lập giọng nói
            if self.voice_id:
                engine.setProperty('voice', self.voice_id)
            
            # Thiết lập tốc độ và âm lượng
            engine.setProperty('rate', self.rate)
            engine.setProperty('volume', self.volume)
            
            # Đọc văn bản
            engine.say(text)
            engine.runAndWait()
            
            # Dừng và xóa engine
            engine.stop()
            del engine
            
        except Exception as e:
            print(f"Lỗi khi đọc giọng nói: {e}")
    
    def stop(self):
        """Dừng đọc - không cần thiết vì engine được tạo mới mỗi lần"""
        pass