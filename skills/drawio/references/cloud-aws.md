# AWS

Group styles, icons and names for AWS. The rules every provider shares (nesting, icon sizes, layout) are in `deployment.md`. The architecture format uses the frames and icon names here too.

Template: `templates/aws-deployment.drawio`. It covers AWS Cloud → region → VPC → two AZs → public, app, and data subnets, with an ALB, NAT gateways, ECS Fargate tasks, RDS primary/standby, and S3. `templates/architecture-aws.drawio` shows the AWS Cloud and VPC frames as architecture boundaries.

## Groups

All groups share this base style. Add one line from the table after it:

```
points=[];outlineConnect=0;gradientColor=none;html=1;whiteSpace=wrap;fontSize=12;fontStyle=0;container=1;pointerEvents=0;collapsible=0;recursiveResize=0;shape=mxgraph.aws4.group;verticalAlign=top;align=left;spacingLeft=30;dashed=0;
```

| Group | Add |
|---|---|
| AWS Cloud | `grIcon=mxgraph.aws4.group_aws_cloud_alt;strokeColor=#232F3E;fillColor=none;fontColor=#232F3E;` |
| Region | `grIcon=mxgraph.aws4.group_region;strokeColor=#00A4A6;fillColor=none;fontColor=#147EBA;dashed=1;` |
| VPC | `grIcon=mxgraph.aws4.group_vpc2;strokeColor=#8C4FFF;fillColor=none;fontColor=#AAB7B8;` |
| Public subnet | `grIcon=mxgraph.aws4.group_security_group;grStroke=0;strokeColor=#7AA116;fillColor=#F2F6E8;fontColor=#248814;` |
| Private subnet | `grIcon=mxgraph.aws4.group_security_group;grStroke=0;strokeColor=#00A4A6;fillColor=#E6F6F7;fontColor=#147EBA;` |

An availability zone is a plain dashed rectangle, not a group shape:
```
fillColor=none;strokeColor=#147EBA;dashed=1;verticalAlign=top;align=center;fontStyle=0;fontColor=#147EBA;fontSize=12;whiteSpace=wrap;html=1;container=1;collapsible=0;
```

## Service icons (resource tiles)

```xml
<mxCell id="ecs-a" value="&lt;b&gt;orders-api&lt;/b&gt;&lt;br&gt;ECS Fargate task" style="sketch=0;outlineConnect=0;fontColor=#232F3E;fillColor=#ED7100;strokeColor=#ffffff;dashed=0;html=1;fontSize=11;aspect=fixed;labelPosition=right;verticalLabelPosition=middle;align=left;verticalAlign=middle;spacingLeft=4;shape=mxgraph.aws4.resourceIcon;resIcon=mxgraph.aws4.fargate;" vertex="1" parent="priv-a">
  <mxGeometry x="126" y="45" width="48" height="48" as="geometry" />
</mxCell>
```

Change `resIcon=` to any `mxgraph.aws4.` name from the index, and set `fillColor` to the service's category color:

| Category | fillColor | Examples `resIcon=mxgraph.aws4.…` |
|---|---|---|
| Compute, containers | `#ED7100` | `ec2`, `lambda`, `fargate`, `ecs`, `eks`, `ecr` |
| Database | `#C925D1` | `rds`, `aurora`, `dynamodb`, `elasticache` |
| Storage | `#7AA116` | `s3` |
| Networking | `#8C4FFF` | `cloudfront`, `api_gateway`, `route_53` |
| App integration | `#E7157B` | `sqs`, `sns` |
| Management | `#E7157B` | `cloudwatch` |
| Security, identity | `#DD344C` | `cognito`, `secrets_manager`, `waf` |

## Resource icons

Resources (a load balancer, a gateway, a bucket) are drawn bare, not as tiles: `shape=mxgraph.aws4.<name>;strokeColor=none;` with the category color as fill:

| Example | fillColor |
|---|---|
| `application_load_balancer` | `#8C4FFF` |
| `nat_gateway`, `internet_gateway` | `#8C4FFF` |
| `users` | `#232F3E` |

## Names to know

| Product | Name in `mxgraph.aws4.` |
|---|---|
| ElastiCache (Redis) | `elasticache_for_redis`, or `elasticache` |
| MSK (Kafka) | `managed_streaming_for_kafka` |
| DocumentDB (MongoDB-compatible) | `documentdb_with_mongodb_compatibility` |
| RDS for PostgreSQL | `postgresql_instance` (a resource), or `rds` |
| Elastic Load Balancing | `elastic_load_balancing`; the ALB is `application_load_balancer` |

## Layout

The layout in `deployment.md`, with AWS's nesting: cloud → region → VPC → AZ → subnet. Size tiles 48px inside subnets and 56px elsewhere.
