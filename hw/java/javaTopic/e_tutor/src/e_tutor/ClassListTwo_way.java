package e_tutor;

public class ClassListTwo_way {

		int var ;
		ClassListTwo_way next;
		ClassListTwo_way previous;
		public ClassListTwo_way() {
			// TODO Auto-generated constructor stub
		}
		public ClassListTwo_way(int var) {
			// TODO Auto-generated constructor stub
			this.var=var;
		}
		public ClassListTwo_way(int var ,ClassListTwo_way next) {
			this.var= var;
			this.next=next;
		}
		//刪除 傳入數值 若無回傳-1
		public int deleteInt(int number) {
			ClassListTwo_way cur=this;
			ClassListTwo_way previous_1=this;
			if(this!=null) {
				while(cur.var!=number) {
					if (cur.next==null) {
						System.out.println("fls");
						return -1;
					}
					previous_1=cur;
					cur=cur.next;
//					System.out.println("cur.var= "+cur.var);
//					System.out.println("cur.next.var"+cur.next.var);
				}
				previous_1.next=cur.next;
				
				return 0;
			}
			return 0;
		}
//		加入數字到最後面
		public void add(int number) {
			ClassListTwo_way cur=this;
			if (this!=null) {
				
				while (cur.next!=null) {
					/*if (cur.next==null) {
						break;
						// 多 思考的邏輯 沒必要
					}*/
//					System.out.println(cur.var);
					cur=cur.next;
				}
			}
			
			cur.next=new ClassListTwo_way(number);
		}

}
