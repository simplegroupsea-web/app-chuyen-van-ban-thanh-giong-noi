import streamlit as st
import docx
from gtts import gTTS
import io

# Cấu hình giao diện trang web
st.set_page_config(page_title="Đọc File Word", page_icon="🎧", layout="centered")

st.title("🎧 Ứng dụng đọc file Word thành Giọng nói")
st.write("Tải lên một file `.docx` của bạn, ứng dụng sẽ trích xuất văn bản và đọc cho bạn nghe!")

# Tạo nút tải file lên web
uploaded_file = st.file_uploader("Chọn file Word (.docx)", type=["docx"])

if uploaded_file is not None:
    try:
        # 1. Đọc nội dung từ file Word được tải lên
        doc = docx.Document(uploaded_file)
        
        # Trích xuất văn bản từ các đoạn văn, bỏ qua dòng trống
        full_text = []
        for para in doc.paragraphs:
            if para.text.strip() != "":
                full_text.append(para.text)
        
        text_content = '\n'.join(full_text)
        
        # Hiển thị nội dung chữ lên màn hình để người dùng kiểm tra
        st.subheader("📝 Nội dung văn bản:")
        st.text_area(label="", value=text_content, height=200)
        
        # 2. Tạo nút bấm để chuyển chữ thành giọng nói
        if st.button("Chuyển thành giọng nói 🔊"):
            if text_content.strip():
                with st.spinner("Đang tạo âm thanh, vui lòng đợi vài giây..."):
                    # Tạo giọng đọc tiếng Việt bằng Google TTS
                    tts = gTTS(text=text_content, lang='vi', slow=False)
                    
                    # Lưu âm thanh vào bộ nhớ tạm thời của trang web
                    audio_buffer = io.BytesIO()
                    tts.write_to_fp(audio_buffer)
                    audio_buffer.seek(0)
                    
                    st.success("Hoàn thành! Mời bạn nghe:")
                    
                    # Hiển thị thanh trình phát nhạc (Play/Pause) lên giao diện web
                    st.audio(audio_buffer, format='audio/mp3')
            else:
                st.warning("File Word của bạn trống, không có chữ để đọc!")
                
    except Exception as e:
        st.error(f"Có lỗi xảy ra khi xử lý file: {e}")