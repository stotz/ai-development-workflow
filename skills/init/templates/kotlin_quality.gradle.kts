// Template for a single Kotlin/JVM module. Merge into build.gradle.kts, do not apply as a script.
// Check the current plugin versions before use.

plugins {
    id("org.jetbrains.kotlinx.kover") version "0.9.8"
    id("org.jetbrains.dokka") version "2.3.0"
}

kotlin {
    // Libraries only: every public declaration must state visibility and return type.
    explicitApi()
}

kover {
    reports {
        verify {
            rule("Line coverage") { minBound(90) }
            // Optional second gate, needs import kotlinx.kover.gradle.plugin.dsl.CoverageUnit:
            // rule("Branch coverage") { minBound(80, CoverageUnit.BRANCH) }
        }
    }
}

dokka {
    dokkaPublications.html {
        failOnWarning.set(true)
    }
    dokkaSourceSets.configureEach {
        reportUndocumented.set(true)
    }
}

// Multi-project build: apply both plugins in every module and aggregate in the root project:
// dependencies {
//     kover(project(":moduleA"))
//     dokka(project(":moduleA"))
// }
