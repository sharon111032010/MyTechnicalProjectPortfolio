package e_tutor;

public class ClassList {
	int var ;
	ClassList next;
	public ClassList() {
		// TODO Auto-generated constructor stub
	}
	public ClassList(int var) {
		// TODO Auto-generated constructor stub
		this.var=var;
	}
	public ClassList(int var ,ClassList next) {
		this.var= var;
		this.next=next;
	}
	//刪除 傳入數值 若無回傳-1
	public int deleteInt(int number) {
		ClassList cur=this;
		ClassList previous=this;
		if(this!=null) {
			while(cur.var!=number) {
				if (cur.next==null) {
					System.out.println("fls");
					return -1;
				}
				previous=cur;
				cur=cur.next;
//				System.out.println("cur.var= "+cur.var);
//				System.out.println("cur.next.var"+cur.next.var);
			}
			previous.next=cur.next;
			
			return 0;
		}
		return 0;
	}
//	加入數字到最後面
	public void add(int number) {
		ClassList cur=this;
		if (this!=null) {
			
			while (cur.next!=null) {
				/*if (cur.next==null) {
					break;
					// 多 思考的邏輯 沒必要
				}*/
//				System.out.println(cur.var);
				cur=cur.next;
			}
		}
		
		cur.next=new ClassList(number);
	}
}
