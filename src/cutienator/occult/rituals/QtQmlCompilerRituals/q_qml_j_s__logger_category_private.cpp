//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsloggingutils_p.h, Qt
//  6.12.0. Edited by hand on 2026-11-25: the rituals of the two friend
//  functions 'operator==' and 'operator!=' of two
//  'LoggerCategoryPrivate' are taken out, with their rows: they call
//  'operatorEqualsImpl', which Qt declares but its library does not
//  offer (undefined reference). Kept as it is when the generator runs
//  again. Checked by hand on 2026-12-05: the two rituals came back at
//  the end on 2026-12-02 and stay as a known gap, since no library of
//  Qt on any system defines 'operatorEqualsImpl' and no Qt source has
//  a body to copy; Summon drops them and Python raises when called.
//  Edited by hand on 2026-12-07:
//  'ritual_meta_type_QQmlJS_LoggerCategoryPrivate' taken out, which the
//  finishing class run of 2026-12-07 added (MetaTypeExpert): the linker
//  refuses the QMetaType Qt's template 'QMetaType::fromType' makes of
//  QQmlJS::LoggerCategoryPrivate, as it needs its 'operatorEqualsImpl',
//  which no library of Qt offers, and refuses it at no ritual alone, so
//  Summon left the whole file out. A retake adds it again; take it out again
//  by hand.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljsloggingutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/qqmljsloggingutils.h>
#include <QtCore/qstring.h>

//  QQmlJS::LoggerCategoryPrivate::LoggerCategoryPrivate()
extern "C" Q_DECL_EXPORT
QQmlJS::LoggerCategoryPrivate *ritual_ZN6QQmlJS21LoggerCategoryPrivateC1Ev() {
  return new QQmlJS::LoggerCategoryPrivate();
}

//  LoggerWarningId QQmlJS::LoggerCategoryPrivate::id() const
extern "C" Q_DECL_EXPORT
QQmlSA::LoggerWarningId *ritual_ZNK6QQmlJS21LoggerCategoryPrivate2idEv(
    const QQmlJS::LoggerCategoryPrivate *self) {
  return new QQmlSA::LoggerWarningId(self->id());
}

//  QString QQmlJS::LoggerCategoryPrivate::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK6QQmlJS21LoggerCategoryPrivate4nameEv(
    const QQmlJS::LoggerCategoryPrivate *self) {
  return new QString(self->name());
}

//  QString QQmlJS::LoggerCategoryPrivate::settingsName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK6QQmlJS21LoggerCategoryPrivate12settingsNameEv(
    const QQmlJS::LoggerCategoryPrivate *self) {
  return new QString(self->settingsName());
}

//  QString QQmlJS::LoggerCategoryPrivate::description() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK6QQmlJS21LoggerCategoryPrivate11descriptionEv(
    const QQmlJS::LoggerCategoryPrivate *self) {
  return new QString(self->description());
}

//  bool QQmlJS::LoggerCategoryPrivate::isEssential() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QQmlJS21LoggerCategoryPrivate11isEssentialEv(
    const QQmlJS::LoggerCategoryPrivate *self) {
  return self->isEssential();
}

//  WarningSeverity QQmlJS::LoggerCategoryPrivate::severity() const
extern "C" Q_DECL_EXPORT
QQmlJS::WarningSeverity ritual_ZNK6QQmlJS21LoggerCategoryPrivate8severityEv(
    const QQmlJS::LoggerCategoryPrivate *self) {
  return self->severity();
}

//  bool QQmlJS::LoggerCategoryPrivate::hasChanged() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QQmlJS21LoggerCategoryPrivate10hasChangedEv(
    const QQmlJS::LoggerCategoryPrivate *self) {
  return self->hasChanged();
}

//  bool QQmlJS::LoggerCategoryPrivate::operator==(const LoggerWarningId
//      warningId) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QQmlJS21LoggerCategoryPrivateeqEN6QQmlSA15LoggerWarningIdE(
    const QQmlJS::LoggerCategoryPrivate *self,
    const QQmlSA::LoggerWarningId *warningId) {
  return self->operator==(*warningId);
}

//  QQmlJS::LoggerCategoryPrivate::~LoggerCategoryPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS21LoggerCategoryPrivateD1Ev(
    QQmlJS::LoggerCategoryPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlJS::LoggerCategoryPrivate::LoggerCategoryPrivate(const
//      QQmlJS::LoggerCategoryPrivate &other)
extern "C" Q_DECL_EXPORT
QQmlJS::LoggerCategoryPrivate *ritual_ZN6QQmlJS21LoggerCategoryPrivateC1ERKS0_(
    const QQmlJS::LoggerCategoryPrivate *other) {
  return new QQmlJS::LoggerCategoryPrivate(*other);
}

//  reads the data member QString QQmlJS::LoggerCategoryPrivate::m_name
extern "C" Q_DECL_EXPORT
QString *ritual_get_6QQmlJS21LoggerCategoryPrivate6m_name(
    QQmlJS::LoggerCategoryPrivate *self) {
  return new QString(self->m_name);
}

//  writes the data member QString QQmlJS::LoggerCategoryPrivate::m_name
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS21LoggerCategoryPrivate6m_name(
    QQmlJS::LoggerCategoryPrivate *self,
    const QString *value) {
  self->m_name = *value;
}

//  reads the data member QString
//      QQmlJS::LoggerCategoryPrivate::m_settingsName
extern "C" Q_DECL_EXPORT
QString *ritual_get_6QQmlJS21LoggerCategoryPrivate14m_settingsName(
    QQmlJS::LoggerCategoryPrivate *self) {
  return new QString(self->m_settingsName);
}

//  writes the data member QString
//      QQmlJS::LoggerCategoryPrivate::m_settingsName
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS21LoggerCategoryPrivate14m_settingsName(
    QQmlJS::LoggerCategoryPrivate *self,
    const QString *value) {
  self->m_settingsName = *value;
}

//  reads the data member QString
//      QQmlJS::LoggerCategoryPrivate::m_description
extern "C" Q_DECL_EXPORT
QString *ritual_get_6QQmlJS21LoggerCategoryPrivate13m_description(
    QQmlJS::LoggerCategoryPrivate *self) {
  return new QString(self->m_description);
}

//  writes the data member QString
//      QQmlJS::LoggerCategoryPrivate::m_description
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS21LoggerCategoryPrivate13m_description(
    QQmlJS::LoggerCategoryPrivate *self,
    const QString *value) {
  self->m_description = *value;
}

//  reads the data member WarningSeverity
//      QQmlJS::LoggerCategoryPrivate::m_severity
extern "C" Q_DECL_EXPORT
QQmlJS::WarningSeverity ritual_get_6QQmlJS21LoggerCategoryPrivate10m_severity(
    QQmlJS::LoggerCategoryPrivate *self) {
  return self->m_severity;
}

//  writes the data member WarningSeverity
//      QQmlJS::LoggerCategoryPrivate::m_severity
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS21LoggerCategoryPrivate10m_severity(
    QQmlJS::LoggerCategoryPrivate *self,
    QQmlJS::WarningSeverity value) {
  self->m_severity = value;
}

//  reads the data member bool QQmlJS::LoggerCategoryPrivate::m_isEssential
extern "C" Q_DECL_EXPORT
bool ritual_get_6QQmlJS21LoggerCategoryPrivate13m_isEssential(
    QQmlJS::LoggerCategoryPrivate *self) {
  return self->m_isEssential;
}

//  writes the data member bool QQmlJS::LoggerCategoryPrivate::m_isEssential
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS21LoggerCategoryPrivate13m_isEssential(
    QQmlJS::LoggerCategoryPrivate *self,
    bool value) {
  self->m_isEssential = value;
}

//  reads the data member bool QQmlJS::LoggerCategoryPrivate::m_changed
extern "C" Q_DECL_EXPORT
bool ritual_get_6QQmlJS21LoggerCategoryPrivate9m_changed(
    QQmlJS::LoggerCategoryPrivate *self) {
  return self->m_changed;
}

//  writes the data member bool QQmlJS::LoggerCategoryPrivate::m_changed
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS21LoggerCategoryPrivate9m_changed(
    QQmlJS::LoggerCategoryPrivate *self,
    bool value) {
  self->m_changed = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

//  QQmlJS::LoggerCategoryPrivate::LoggerCategoryPrivate(const QString &name,
//      const QString &settingsName, const QString &description,
//      WarningSeverity severity, LoggerCategory::Essentiality essentiality)
extern "C" Q_DECL_EXPORT
QQmlJS::LoggerCategoryPrivate *ritual_ZN6QQmlJS21LoggerCategoryPrivateC1ERK7QStringS3_S3_N6QQmlSA15WarningSeverityENS_14LoggerCategory12EssentialityE(
    const QString *name,
    const QString *settingsName,
    const QString *description,
    QQmlJS::WarningSeverity severity,
    QQmlJS::LoggerCategory::Essentiality essentiality) {
  return new QQmlJS::LoggerCategoryPrivate(
      *name,
      *settingsName,
      *description,
      severity,
      essentiality);
}

//  void QQmlJS::LoggerCategoryPrivate::setSeverity(WarningSeverity a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS21LoggerCategoryPrivate11setSeverityEN6QQmlSA15WarningSeverityE(
    QQmlJS::LoggerCategoryPrivate *self,
    QQmlJS::WarningSeverity a0) {
  self->setSeverity(a0);
}

//  LoggerCategoryPrivate *QQmlJS::LoggerCategoryPrivate::get(LoggerCategory
//      *a0)
extern "C" Q_DECL_EXPORT
QQmlJS::LoggerCategoryPrivate *ritual_ZN6QQmlJS21LoggerCategoryPrivate3getEPNS_14LoggerCategoryE(
    QQmlJS::LoggerCategory *a0) {
  return QQmlJS::LoggerCategoryPrivate::get(a0);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  bool operator==(const LoggerCategoryPrivate &lhs, const
//      LoggerCategoryPrivate &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN6QQmlJSeqERKNS_21LoggerCategoryPrivateES2_(
    const QQmlJS::LoggerCategoryPrivate *lhs,
    const QQmlJS::LoggerCategoryPrivate *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const LoggerCategoryPrivate &lhs, const
//      LoggerCategoryPrivate &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN6QQmlJSneERKNS_21LoggerCategoryPrivateES2_(
    const QQmlJS::LoggerCategoryPrivate *lhs,
    const QQmlJS::LoggerCategoryPrivate *rhs) {
  return operator!=(*lhs, *rhs);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>
