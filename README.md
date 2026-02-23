# Bonita web pages sp

Contains Bonita Portal web pages.

# Build

## Requirements

* Java 11
* UI Designer is used to build the pages. It must be installed in your local maven repository prior to building bonita-web-pages
  * look at the build.gradle file to know which UI Designer is required to build the pages
  * install the UI Designer as described in the [UI Designer repository](https://github.com/kireibpm/kireibpm-ui-designer)

### Note on UI Designer versioning

We currently keep the UI Designer runtime version at `1.19.0` (not `1.0.0`).
Reason: the build relies on `com.bonitasoft.gradle.bonita-uid`, which enforces a minimum supported UI Designer version (>= `1.13.5`) and expects the runtime artifact under legacy coordinates `org.bonitasoft.web:ui-designer-backend-webapp:<version>`.
Until we can replace/remove this plugin, we keep a compatible version and ship a legacy alias of the runtime artifact.

### TODO (cleanup)

- Understand the role of `com.bonitasoft.gradle.bonita-uid` and how to replace or remove it.
- Remove the extra legacy coordinates `org.bonitasoft.web:ui-designer-backend-webapp` once the plugin is gone.
- Reset UI Designer runtime versioning from `1.19.0` to `1.0.0` so KireiBPM web artifacts share a consistent version.

## Proxy/cache (recommended for OSS stability)

To reduce the risk of build failures when upstream registries are slow/unavailable (Gradle Plugin Portal / Maven Central), you can use a Nexus Repository OSS (or similar) as a proxy/cache.

This project supports an optional Nexus base URL:

- Env: `KIREIBPM_NEXUS_BASE_URL=https://repo.kireibpm.org`
- Or Gradle property: `-Pkireibpm.nexusBaseUrl=https://repo.kireibpm.org`

Conventional repository names used by the build:

- `${base}/repository/gradle-plugins/` (a *proxy* to `https://plugins.gradle.org/m2/`)
- `${base}/repository/maven-public/` (a *group* that should include at least a proxy to Maven Central)

If you prefer setting the Maven group URL explicitly, use:

- Env: `KIREIBPM_NEXUS_MAVEN_PUBLIC_URL=...`
- Or Gradle property: `-Pkireibpm.nexusMavenPublicUrl=...`
  
## Gradle Tasks

The following tasks should be executed with the Gradle wrapper (gradlew(.bat)) to avoid version compatibility issues

### Build artifacts

``./gradlew build``

### Run pages tests

``./gradlew runTestChrome``

### UID pages development

You can start an UI Designer development environment using

``./gradlew runUID``

project properties can be used to specify where bonita is located and the credentials to log in with.

``./gradlew runUID -PbonitaUrl=http://localhost:8080 -PbonitaUser=walter.bates -PbonitaPassword=bpm``


### Version
Version is declared in gradle.properties

To override the current version on build, use the parameter **-Pversion** like:

```
 ./gradlew -Pversion=7.9.3 <tasks>
```


### Extra repositories

repositories can be added using comma separated list of repositories
using property `extraRepositories` in format `repo_name::repo_url`

credentials can be passed using properties `repo_nameUsername` and
`repo_namePassword`

it can be configured using `-PextraRepositories=` or gradle.properties
file.

example of gradle properties set in `~/.gradle/gradle.properties`

```properties
extraRepositories=releases::https://repo1/releases,snapshots::https://repo2/snapshots/
releasesUsername=username
releasesPassword=password
snapshotsUsername=username
snapshotsPassword=password
```

The same can be done for publishing repository (single repo) using property `altDeploymentRepository`
