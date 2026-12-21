import matplotlib.pyplot as plt

# ==========================================
# ADAM10 발현 억제에 따른 IL-1β 분비량 그래프
# 아래 수치는 예시입니다.
# 실제 보고서에 사용할 때는 원논문에서 확인한 수치로 교체하세요.
# ==========================================

# 1. 데이터 입력
conditions = [
    "Control",
    "ADAM10 siRNA #1",
    "ADAM10 siRNA #3",
    "ADAM10 siRNA #4",
    "ADAM10 siRNA #5"
]

il1b = [6000, 1900, 1700, 1900, 2400]  # 예시값 (pg/mL)

# 2. 그래프 생성
plt.figure(figsize=(9, 5))
bars = plt.bar(conditions, il1b)

# 3. 제목과 축 이름
plt.title("Effect of ADAM10 Knockdown on IL-1β Secretion")
plt.xlabel("Experimental Group")
plt.ylabel("IL-1β Secretion (pg/mL)")

# 4. 막대 위에 데이터값 표시
for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height,
        f"{height:.0f}",
        ha="center",
        va="bottom"
    )

# 5. 그래프 서식
plt.ylim(0, max(il1b) * 1.2)
plt.xticks(rotation=15)
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

# 6. 보고서 삽입용 고해상도 PNG 저장
plt.savefig("ADAM10_IL1b_graph.png", dpi=300, bbox_inches="tight")

# 7. 그래프 표시
plt.show()
