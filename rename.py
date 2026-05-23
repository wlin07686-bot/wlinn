import os
import re

def rename_png_files():
	dir_path = os.path.dirname(os.path.abspath(__file__))
	pattern = re.compile(r"^bg_ss(\d{2})\.png$", re.IGNORECASE)
	files = [f for f in os.listdir(dir_path) if f.lower().endswith(".png")]
	matching_indices = []
	non_matching_files = []
	for f in files:
		match = pattern.match(f)
		if match:
			matching_indices.append(int(match.group(1)))
		else:
			non_matching_files.append(f)
	max_num = max(matching_indices) if matching_indices else -1
	next_num = max_num + 1
	non_matching_files.sort()
	for f in non_matching_files:
		if next_num > 99:
			print(f"警告：序列已超过上限 99，无法为 {f} 进行两位数格式重命名！")
			break
		new_name = f"bg_ss{next_num:02d}.png"
		old_path = os.path.join(dir_path, f)
		new_path = os.path.join(dir_path, new_name)
		os.rename(old_path, new_path)
		print(f"成功重命名: {f} -> {new_name}")
		next_num += 1

if __name__ == "__main__":
	rename_png_files()