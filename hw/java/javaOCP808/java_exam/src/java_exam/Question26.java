package java_exam;

import java.util.ArrayList;
import java.util.List;

public class Question26 {

	public static void main(String[] args) {
		// TODO Auto-generated method stub
		List<String> names= new ArrayList<>();
		names.add("Robb");
		names.add("Bran");
		names.add("Rick");
		names.add("Bran");
		
		System.out.println(names.remove("Bran"));
		/*
		 * 從此列表中刪除指定元素的首次出現，如果存在（可選操作）。 
		 * 如果此列表不包含該元素，則保持不變。 
		 * 更正式地說，刪除索引為i最低的元素，
		 * 使Objects.equals(o, get(i))（如果存在這樣的元素）。 
		 * 如果此列表包含指定元素，則返回 true（或者等效，如果此列表因呼叫而更改）。*/
//		if (names.remove("Bran")) {
//			names.remove("Jon");
//			System.out.println("ksfjls");
//			System.out.println(names.remove("Bran"));
//		}
		System.out.println(names);
	}

}
