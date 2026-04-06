import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import platform


def set_korean_font():
    """OS에 따라 한글 폰트를 설정하는 함수"""
    if platform.system() == "Windows":
        plt.rc('font', family='Malgun Gothic')
    elif platform.system() == "Darwin":  # Mac
        plt.rc('font', family='AppleGothic')

    # 마이너스 기호 깨짐 방지
    plt.rcParams['axes.unicode_minus'] = False


def load_data():
    """CSV 파일을 업로드하고 데이터프레임을 반환하는 함수"""
    uploaded_file = st.file_uploader("CSV 파일을 업로드하세요", type=["csv"])
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
        return df
    return None


def display_preview(df):
    """데이터의 상위 5개 행을 보여주는 함수"""
    st.subheader("데이터 미리보기")
    st.write(df.head())


def plot_scatter(df):
    """사용자 설정을 반영하여 산점도를 그리는 함수"""
    set_korean_font()  # 한글 폰트 적용

    st.subheader("산점도 대상 컬럼 선택")

    cols = df.columns.tolist()
    x_axis = st.selectbox("X축 (설명 변수)", cols)
    y_axis = st.selectbox("Y축 (반응 변수)", cols)
    color_var = st.selectbox("색상으로 구분할 범주 컬럼 (선택)", [None] + cols)

    show_regression = st.checkbox("추세선(회귀선) 표시", value=True)

    fig, ax = plt.subplots(figsize=(10, 6))

    # 회귀선 그리기
    if show_regression:
        sns.regplot(data=df, x=x_axis, y=y_axis, ax=ax, scatter=False, color="red")

    # 산점도 그리기 (hue 옵션으로 범례 생성)
    sns.scatterplot(data=df, x=x_axis, y=y_axis, hue=color_var, ax=ax, s=100)

    # 제목 및 축 레이블 설정
    ax.set_title(f"{x_axis}와(과) {y_axis}의 관계 (Scatter Plot)")
    ax.set_xlabel(x_axis)
    ax.set_ylabel(y_axis)

    # 범례 위치 최적화
    if color_var:
        ax.legend(title=color_var)

    st.pyplot(fig)


def main():
    """프로그램 실행 메인 함수"""
    st.title("변수 관계 시각화 프로그램")

    df = load_data()

    if df is not None:
        display_preview(df)
        plot_scatter(df)
    else:
        st.info("분석을 시작하려면 CSV 파일을 업로드해 주세요.")


if __name__ == "__main__":
    main()