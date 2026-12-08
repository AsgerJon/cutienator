//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qfontdatabase_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qfontdatabase_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qfont_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>

//  QFontDatabasePrivate::QFontDatabasePrivate()
extern "C" Q_DECL_EXPORT
QFontDatabasePrivate *ritual_ZN20QFontDatabasePrivateC1Ev() {
  return new QFontDatabasePrivate();
}

//  QFontDatabasePrivate::~QFontDatabasePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QFontDatabasePrivateD1Ev(QFontDatabasePrivate *self) {
  delete self;
}

//  void QFontDatabasePrivate::clearFamilies()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QFontDatabasePrivate13clearFamiliesEv(
    QFontDatabasePrivate *self) {
  self->clearFamilies();
}

//  QtFontFamily *QFontDatabasePrivate::family(const QString &f,
//      FamilyRequestFlags flags)
extern "C" Q_DECL_EXPORT
QtFontFamily *ritual_ZN20QFontDatabasePrivate6familyERK7QStringNS_18FamilyRequestFlagsE(
    QFontDatabasePrivate *self,
    const QString *f,
    QFontDatabasePrivate::FamilyRequestFlags flags) {
  return self->family(*f, flags);
}

//  int QFontDatabasePrivate::addAppFont(const QByteArray &fontData, const
//      QString &fileName)
extern "C" Q_DECL_EXPORT
int ritual_ZN20QFontDatabasePrivate10addAppFontERK10QByteArrayRK7QString(
    QFontDatabasePrivate *self,
    const QByteArray *fontData,
    const QString *fileName) {
  return self->addAppFont(*fontData, *fileName);
}

//  bool QFontDatabasePrivate::isApplicationFont(const QString &fileName)
extern "C" Q_DECL_EXPORT
bool ritual_ZN20QFontDatabasePrivate17isApplicationFontERK7QString(
    QFontDatabasePrivate *self,
    const QString *fileName) {
  return self->isApplicationFont(*fileName);
}

//  void
//      QFontDatabasePrivate::setApplicationFallbackFontFamilies(ExtendedScri
//      pt script, const QStringList &familyNames)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QFontDatabasePrivate34setApplicationFallbackFontFamiliesENS_14ExtendedScriptERK5QListI7QStringE(
    QFontDatabasePrivate *self,
    QFontDatabasePrivate::ExtendedScript script,
    const QList<QString> *familyNames) {
  self->setApplicationFallbackFontFamilies(script, *familyNames);
}

//  QStringList
//      QFontDatabasePrivate::applicationFallbackFontFamilies(ExtendedScript
//      script)
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN20QFontDatabasePrivate31applicationFallbackFontFamiliesENS_14ExtendedScriptE(
    QFontDatabasePrivate *self,
    QFontDatabasePrivate::ExtendedScript script) {
  return new QList<QString>(self->applicationFallbackFontFamilies(script));
}

//  bool
//      QFontDatabasePrivate::removeApplicationFallbackFontFamily(ExtendedScr
//      ipt script, const QString &familyName)
extern "C" Q_DECL_EXPORT
bool ritual_ZN20QFontDatabasePrivate35removeApplicationFallbackFontFamilyENS_14ExtendedScriptERK7QString(
    QFontDatabasePrivate *self,
    QFontDatabasePrivate::ExtendedScript script,
    const QString *familyName) {
  return self->removeApplicationFallbackFontFamily(script, *familyName);
}

//  void
//      QFontDatabasePrivate::addApplicationFallbackFontFamily(ExtendedScript
//      script, const QString &familyName)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QFontDatabasePrivate32addApplicationFallbackFontFamilyENS_14ExtendedScriptERK7QString(
    QFontDatabasePrivate *self,
    QFontDatabasePrivate::ExtendedScript script,
    const QString *familyName) {
  self->addApplicationFallbackFontFamily(script, *familyName);
}

//  QFontDatabasePrivate *QFontDatabasePrivate::instance()
extern "C" Q_DECL_EXPORT
QFontDatabasePrivate *ritual_ZN20QFontDatabasePrivate8instanceEv() {
  return QFontDatabasePrivate::instance();
}

//  void QFontDatabasePrivate::parseFontName(const QString &name, QString
//      &foundry, QString &family)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QFontDatabasePrivate13parseFontNameERK7QStringRS0_S3_(
    const QString *name,
    QString *foundry,
    QString *family) {
  QFontDatabasePrivate::parseFontName(*name, *foundry, *family);
}

//  QString QFontDatabasePrivate::resolveFontFamilyAlias(const QString
//      &family)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN20QFontDatabasePrivate22resolveFontFamilyAliasERK7QString(
    const QString *family) {
  return new QString(QFontDatabasePrivate::resolveFontFamilyAlias(*family));
}

//  QFontEngine *QFontDatabasePrivate::findFont(const QFontDef &request, int
//      script, bool preferScriptOverFamily)
extern "C" Q_DECL_EXPORT
QFontEngine *ritual_ZN20QFontDatabasePrivate8findFontERK8QFontDefib(
    const QFontDef *request,
    int script,
    bool preferScriptOverFamily) {
  return QFontDatabasePrivate::findFont(
      *request,
      script,
      preferScriptOverFamily);
}

//  void QFontDatabasePrivate::load(const QFontPrivate *d, int script)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QFontDatabasePrivate4loadEPK12QFontPrivatei(
    const QFontPrivate *d,
    int script) {
  QFontDatabasePrivate::load(d, script);
}

//  QFontDatabasePrivate *QFontDatabasePrivate::ensureFontDatabase()
extern "C" Q_DECL_EXPORT
QFontDatabasePrivate *ritual_ZN20QFontDatabasePrivate18ensureFontDatabaseEv() {
  return QFontDatabasePrivate::ensureFontDatabase();
}

//  void QFontDatabasePrivate::invalidate()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QFontDatabasePrivate10invalidateEv(
    QFontDatabasePrivate *self) {
  self->invalidate();
}

//  int QFontDatabasePrivate::match(int script, const QFontDef &request,
//      const QString &family_name, const QString &foundry_name, QtFontDesc
//      *desc, const QList<int> &blacklistedFamilies, unsigned int
//      *resultingScore)
extern "C" Q_DECL_EXPORT
int ritual_ZN20QFontDatabasePrivate5matchEiRK8QFontDefRK7QStringS5_P10QtFontDescRK5QListIiEPj(
    int script,
    const QFontDef *request,
    const QString *family_name,
    const QString *foundry_name,
    QtFontDesc *desc,
    const QList<int> *blacklistedFamilies,
    unsigned int *resultingScore) {
  return QFontDatabasePrivate::match(
      script,
      *request,
      *family_name,
      *foundry_name,
      desc,
      *blacklistedFamilies,
      resultingScore);
}

//  unsigned int QFontDatabasePrivate::bestFoundry(int script, unsigned int
//      score, int styleStrategy, const QtFontFamily *family, const QString
//      &foundry_name, QtFontStyle::Key styleKey, int pixelSize, char pitch,
//      QtFontDesc *desc, const QString &styleName)
extern "C" Q_DECL_EXPORT
unsigned int ritual_ZN20QFontDatabasePrivate11bestFoundryEijiPK12QtFontFamilyRK7QStringN11QtFontStyle3KeyEicP10QtFontDescS5_(
    int script,
    unsigned int score,
    int styleStrategy,
    const QtFontFamily *family,
    const QString *foundry_name,
    const QtFontStyle::Key *styleKey,
    int pixelSize,
    char pitch,
    QtFontDesc *desc,
    const QString *styleName) {
  return QFontDatabasePrivate::bestFoundry(
      script,
      score,
      styleStrategy,
      family,
      *foundry_name,
      *styleKey,
      pixelSize,
      pitch,
      desc,
      *styleName);
}

//  QFontEngine *QFontDatabasePrivate::loadSingleEngine(int script, const
//      QFontDef &request, QtFontFamily *family, QtFontFoundry *foundry,
//      QtFontStyle *style, QtFontSize *size)
extern "C" Q_DECL_EXPORT
QFontEngine *ritual_ZN20QFontDatabasePrivate16loadSingleEngineEiRK8QFontDefP12QtFontFamilyP13QtFontFoundryP11QtFontStyleP10QtFontSize(
    int script,
    const QFontDef *request,
    QtFontFamily *family,
    QtFontFoundry *foundry,
    QtFontStyle *style,
    QtFontSize *size) {
  return QFontDatabasePrivate::loadSingleEngine(
      script,
      *request,
      family,
      foundry,
      style,
      size);
}

//  QFontEngine *QFontDatabasePrivate::loadEngine(int script, const QFontDef
//      &request, QtFontFamily *family, QtFontFoundry *foundry, QtFontStyle
//      *style, QtFontSize *size)
extern "C" Q_DECL_EXPORT
QFontEngine *ritual_ZN20QFontDatabasePrivate10loadEngineEiRK8QFontDefP12QtFontFamilyP13QtFontFoundryP11QtFontStyleP10QtFontSize(
    int script,
    const QFontDef *request,
    QtFontFamily *family,
    QtFontFoundry *foundry,
    QtFontStyle *style,
    QtFontSize *size) {
  return QFontDatabasePrivate::loadEngine(
      script,
      *request,
      family,
      foundry,
      style,
      size);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member int QFontDatabasePrivate::count
extern "C" Q_DECL_EXPORT
int ritual_get_20QFontDatabasePrivate5count(QFontDatabasePrivate *self) {
  return self->count;
}

//  writes the data member int QFontDatabasePrivate::count
extern "C" Q_DECL_EXPORT
void ritual_set_20QFontDatabasePrivate5count(
    QFontDatabasePrivate *self,
    int value) {
  self->count = value;
}

//  reads the data member QtFontFamily ** QFontDatabasePrivate::families
extern "C" Q_DECL_EXPORT
QtFontFamily **ritual_get_20QFontDatabasePrivate8families(
    QFontDatabasePrivate *self) {
  return self->families;
}

//  writes the data member QtFontFamily ** QFontDatabasePrivate::families
extern "C" Q_DECL_EXPORT
void ritual_set_20QFontDatabasePrivate8families(
    QFontDatabasePrivate *self,
    QtFontFamily **value) {
  self->families = value;
}

//  reads the data member bool QFontDatabasePrivate::populated
extern "C" Q_DECL_EXPORT
bool ritual_get_20QFontDatabasePrivate9populated(
    QFontDatabasePrivate *self) {
  return self->populated;
}

//  writes the data member bool QFontDatabasePrivate::populated
extern "C" Q_DECL_EXPORT
void ritual_set_20QFontDatabasePrivate9populated(
    QFontDatabasePrivate *self,
    bool value) {
  self->populated = value;
}

//  reads the data member QList<ApplicationFont>
//      QFontDatabasePrivate::applicationFonts
extern "C" Q_DECL_EXPORT
QList<QFontDatabasePrivate::ApplicationFont> *ritual_get_20QFontDatabasePrivate16applicationFonts(
    QFontDatabasePrivate *self) {
  return &self->applicationFonts;
}

//  writes the data member QList<ApplicationFont>
//      QFontDatabasePrivate::applicationFonts
extern "C" Q_DECL_EXPORT
void ritual_set_20QFontDatabasePrivate16applicationFonts(
    QFontDatabasePrivate *self,
    const QList<QFontDatabasePrivate::ApplicationFont> *value) {
  self->applicationFonts = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QFontDatabasePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFontDatabasePrivate() {
  return new QMetaType(QMetaType::fromType<QFontDatabasePrivate>());
}
