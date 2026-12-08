//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qiconloader_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if !defined(QT_NO_ICON)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qiconloader_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QIconLoader::QIconLoader()
extern "C" Q_DECL_EXPORT
QIconLoader *ritual_ZN11QIconLoaderC1Ev() {
  return new QIconLoader();
}

//  QThemeIconInfo QIconLoader::loadIcon(const QString &iconName) const
extern "C" Q_DECL_EXPORT
QThemeIconInfo *ritual_ZNK11QIconLoader8loadIconERK7QString(
    const QIconLoader *self,
    const QString *iconName) {
  return new QThemeIconInfo(self->loadIcon(*iconName));
}

//  uint QIconLoader::themeKey() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK11QIconLoader8themeKeyEv(const QIconLoader *self) {
  return self->themeKey();
}

//  QString QIconLoader::themeName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QIconLoader9themeNameEv(const QIconLoader *self) {
  return new QString(self->themeName());
}

//  void QIconLoader::setThemeName(const QString &themeName)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QIconLoader12setThemeNameERK7QString(
    QIconLoader *self,
    const QString *themeName) {
  self->setThemeName(*themeName);
}

//  QString QIconLoader::fallbackThemeName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QIconLoader17fallbackThemeNameEv(
    const QIconLoader *self) {
  return new QString(self->fallbackThemeName());
}

//  void QIconLoader::setFallbackThemeName(const QString &themeName)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QIconLoader20setFallbackThemeNameERK7QString(
    QIconLoader *self,
    const QString *themeName) {
  self->setFallbackThemeName(*themeName);
}

//  QIconTheme QIconLoader::theme()
extern "C" Q_DECL_EXPORT
QIconTheme *ritual_ZN11QIconLoader5themeEv(QIconLoader *self) {
  return new QIconTheme(self->theme());
}

//  void QIconLoader::setThemeSearchPath(const QStringList &searchPaths)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QIconLoader18setThemeSearchPathERK5QListI7QStringE(
    QIconLoader *self,
    const QList<QString> *searchPaths) {
  self->setThemeSearchPath(*searchPaths);
}

//  QStringList QIconLoader::themeSearchPaths() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK11QIconLoader16themeSearchPathsEv(
    const QIconLoader *self) {
  return new QList<QString>(self->themeSearchPaths());
}

//  void QIconLoader::setFallbackSearchPaths(const QStringList &searchPaths)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QIconLoader22setFallbackSearchPathsERK5QListI7QStringE(
    QIconLoader *self,
    const QList<QString> *searchPaths) {
  self->setFallbackSearchPaths(*searchPaths);
}

//  QStringList QIconLoader::fallbackSearchPaths() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK11QIconLoader19fallbackSearchPathsEv(
    const QIconLoader *self) {
  return new QList<QString>(self->fallbackSearchPaths());
}

//  QIconLoader *QIconLoader::instance()
extern "C" Q_DECL_EXPORT
QIconLoader *ritual_ZN11QIconLoader8instanceEv() {
  return QIconLoader::instance();
}

//  void QIconLoader::updateSystemTheme()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QIconLoader17updateSystemThemeEv(QIconLoader *self) {
  self->updateSystemTheme();
}

//  void QIconLoader::invalidateKey()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QIconLoader13invalidateKeyEv(QIconLoader *self) {
  self->invalidateKey();
}

//  void QIconLoader::ensureInitialized()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QIconLoader17ensureInitializedEv(QIconLoader *self) {
  self->ensureInitialized();
}

//  bool QIconLoader::hasUserTheme() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QIconLoader12hasUserThemeEv(const QIconLoader *self) {
  return self->hasUserTheme();
}

//  QIconEngine *QIconLoader::iconEngine(const QString &iconName) const
extern "C" Q_DECL_EXPORT
QIconEngine *ritual_ZNK11QIconLoader10iconEngineERK7QString(
    const QIconLoader *self,
    const QString *iconName) {
  return self->iconEngine(*iconName);
}

//  QThemeIconInfo QIconLoader::findIconHelper(const QString &themeName,
//      const QString &iconName, QStringList &visited, DashRule rule) const
extern "C" Q_DECL_EXPORT
QThemeIconInfo *ritual_ZNK11QIconLoader14findIconHelperERK7QStringS2_R5QListIS0_ENS_8DashRuleE(
    const QIconLoader *self,
    const QString *themeName,
    const QString *iconName,
    QStringList *visited,
    QIconLoader::DashRule rule) {
  return new QThemeIconInfo(
      self->findIconHelper(
          *themeName,
          *iconName,
          *visited,
          rule));
}

//  QThemeIconInfo QIconLoader::lookupFallbackIcon(const QString &iconName)
//      const
extern "C" Q_DECL_EXPORT
QThemeIconInfo *ritual_ZNK11QIconLoader18lookupFallbackIconERK7QString(
    const QIconLoader *self,
    const QString *iconName) {
  return new QThemeIconInfo(self->lookupFallbackIcon(*iconName));
}

//  QIconLoader::~QIconLoader()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QIconLoaderD1Ev(QIconLoader *self) {
  delete self;
}

#endif  // !defined(QT_NO_ICON)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_ICON)

//  QIconLoader::QIconLoader(const QIconLoader &other)
extern "C" Q_DECL_EXPORT
QIconLoader *ritual_ZN11QIconLoaderC1ERKS_(const QIconLoader *other) {
  return new QIconLoader(*other);
}

//  reads the data member uint QIconLoader::m_themeKey
extern "C" Q_DECL_EXPORT
uint ritual_get_11QIconLoader10m_themeKey(QIconLoader *self) {
  return self->m_themeKey;
}

//  writes the data member uint QIconLoader::m_themeKey
extern "C" Q_DECL_EXPORT
void ritual_set_11QIconLoader10m_themeKey(QIconLoader *self, uint value) {
  self->m_themeKey = value;
}

//  reads the data member bool QIconLoader::m_supportsSvg
extern "C" Q_DECL_EXPORT
bool ritual_get_11QIconLoader13m_supportsSvg(QIconLoader *self) {
  return self->m_supportsSvg;
}

//  writes the data member bool QIconLoader::m_supportsSvg
extern "C" Q_DECL_EXPORT
void ritual_set_11QIconLoader13m_supportsSvg(QIconLoader *self, bool value) {
  self->m_supportsSvg = value;
}

//  reads the data member bool QIconLoader::m_initialized
extern "C" Q_DECL_EXPORT
bool ritual_get_11QIconLoader13m_initialized(QIconLoader *self) {
  return self->m_initialized;
}

//  writes the data member bool QIconLoader::m_initialized
extern "C" Q_DECL_EXPORT
void ritual_set_11QIconLoader13m_initialized(QIconLoader *self, bool value) {
  self->m_initialized = value;
}

//  reads the data member QString QIconLoader::m_userTheme
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QIconLoader11m_userTheme(QIconLoader *self) {
  return new QString(self->m_userTheme);
}

//  writes the data member QString QIconLoader::m_userTheme
extern "C" Q_DECL_EXPORT
void ritual_set_11QIconLoader11m_userTheme(
    QIconLoader *self,
    const QString *value) {
  self->m_userTheme = *value;
}

//  reads the data member QString QIconLoader::m_userFallbackTheme
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QIconLoader19m_userFallbackTheme(QIconLoader *self) {
  return new QString(self->m_userFallbackTheme);
}

//  writes the data member QString QIconLoader::m_userFallbackTheme
extern "C" Q_DECL_EXPORT
void ritual_set_11QIconLoader19m_userFallbackTheme(
    QIconLoader *self,
    const QString *value) {
  self->m_userFallbackTheme = *value;
}

//  reads the data member QString QIconLoader::m_systemTheme
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QIconLoader13m_systemTheme(QIconLoader *self) {
  return new QString(self->m_systemTheme);
}

//  writes the data member QString QIconLoader::m_systemTheme
extern "C" Q_DECL_EXPORT
void ritual_set_11QIconLoader13m_systemTheme(
    QIconLoader *self,
    const QString *value) {
  self->m_systemTheme = *value;
}

//  reads the data member QStringList QIconLoader::m_iconDirs
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_11QIconLoader10m_iconDirs(QIconLoader *self) {
  return &self->m_iconDirs;
}

//  writes the data member QStringList QIconLoader::m_iconDirs
extern "C" Q_DECL_EXPORT
void ritual_set_11QIconLoader10m_iconDirs(
    QIconLoader *self,
    const QList<QString> *value) {
  self->m_iconDirs = *value;
}

//  reads the data member QStringList QIconLoader::m_fallbackDirs
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_11QIconLoader14m_fallbackDirs(QIconLoader *self) {
  return &self->m_fallbackDirs;
}

//  writes the data member QStringList QIconLoader::m_fallbackDirs
extern "C" Q_DECL_EXPORT
void ritual_set_11QIconLoader14m_fallbackDirs(
    QIconLoader *self,
    const QList<QString> *value) {
  self->m_fallbackDirs = *value;
}

//  reads the data member QString QIconLoader::m_iconName
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QIconLoader10m_iconName(QIconLoader *self) {
  return new QString(self->m_iconName);
}

//  writes the data member QString QIconLoader::m_iconName
extern "C" Q_DECL_EXPORT
void ritual_set_11QIconLoader10m_iconName(
    QIconLoader *self,
    const QString *value) {
  self->m_iconName = *value;
}

#endif  // !defined(QT_NO_ICON)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_ICON)

//  the QMetaType of QIconLoader, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QIconLoader() {
  return new QMetaType(QMetaType::fromType<QIconLoader>());
}

#endif  // !defined(QT_NO_ICON)
