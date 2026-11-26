# Campus Maintenance Desk · From a repair request to an admin report

A student reports a fault. Maintenance staff need to find the ticket and update it as work progresses. An administrator has a different question: how many repairs are still under way? Our team built a Java application for both workflows using Spring Boot, Thymeleaf, MyBatis and MySQL.

### One reporting decision

An assigned ticket and a ticket marked *In Progress* have distinct meanings to the staff member doing the repair. In the admin status chart, they contribute to the same *In Progress* total. Two assigned tickets and one in progress, for example, contribute three to that chart category. The underlying tickets keep their individual statuses.

My changes connected the MyBatis aggregation to the Spring application and the Thymeleaf report. The chart reads status labels and counts from the query results. A small set of tickets with known statuses gives a way to check the feature across layers, from the rows in the database to the count an administrator sees.

### My role

I designed interface wireframes, coordinated Jira tasks and team meetings as Scrum Master, and contributed code fixes to the ticket workflows and admin reports. The status chart is one example where a UI decision affected the database query as well as the page.
