plugins {
    id("org.jetbrains.intellij.platform") version "2.3.0"
}

group   = "com.pawelborkar"
version = "1.0.0"

repositories {
    mavenCentral()
    intellijPlatform {
        defaultRepositories()
    }
}

dependencies {
    intellijPlatform {
        // Minimum IDE version to test against (Community Edition is free to download)
        intellijIdeaCommunity("2024.1")
        pluginVerifier()
        zipSigner()
    }
}

intellijPlatform {
    pluginConfiguration {
        name    = "JellyFish Theme"
        id      = "com.pawelborkar.jellyfish"
        version = "1.0.0"

        ideaVersion {
            sinceBuild = "232"    // IntelliJ 2023.2+
            untilBuild = "251.*"  // IntelliJ 2025.1
        }
    }

    signing {
        certificateChain = providers.environmentVariable("CERTIFICATE_CHAIN")
        privateKey        = providers.environmentVariable("PRIVATE_KEY")
        password          = providers.environmentVariable("PRIVATE_KEY_PASSWORD")
    }

    publishing {
        token = providers.environmentVariable("PUBLISH_TOKEN")
    }
}
