//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qunicodetables_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qunicodetables_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QUnicodeTables::Properties::~Properties()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QUnicodeTables10PropertiesD1Ev(
    QUnicodeTables::Properties *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QUnicodeTables::Properties::Properties()
extern "C" Q_DECL_EXPORT
QUnicodeTables::Properties *ritual_ZN14QUnicodeTables10PropertiesC1Ev() {
  return new QUnicodeTables::Properties();
}

//  QUnicodeTables::Properties::Properties(const QUnicodeTables::Properties
//      &other)
extern "C" Q_DECL_EXPORT
QUnicodeTables::Properties *ritual_ZN14QUnicodeTables10PropertiesC1ERKS0_(
    const QUnicodeTables::Properties *other) {
  return new QUnicodeTables::Properties(*other);
}

//  reads the data member ushort QUnicodeTables::Properties::category
extern "C" Q_DECL_EXPORT
ushort ritual_get_14QUnicodeTables10Properties8category(
    QUnicodeTables::Properties *self) {
  return self->category;
}

//  writes the data member ushort QUnicodeTables::Properties::category
extern "C" Q_DECL_EXPORT
void ritual_set_14QUnicodeTables10Properties8category(
    QUnicodeTables::Properties *self,
    ushort value) {
  self->category = value;
}

//  reads the data member ushort QUnicodeTables::Properties::direction
extern "C" Q_DECL_EXPORT
ushort ritual_get_14QUnicodeTables10Properties9direction(
    QUnicodeTables::Properties *self) {
  return self->direction;
}

//  writes the data member ushort QUnicodeTables::Properties::direction
extern "C" Q_DECL_EXPORT
void ritual_set_14QUnicodeTables10Properties9direction(
    QUnicodeTables::Properties *self,
    ushort value) {
  self->direction = value;
}

//  reads the data member ushort QUnicodeTables::Properties::emojiFlags
extern "C" Q_DECL_EXPORT
ushort ritual_get_14QUnicodeTables10Properties10emojiFlags(
    QUnicodeTables::Properties *self) {
  return self->emojiFlags;
}

//  writes the data member ushort QUnicodeTables::Properties::emojiFlags
extern "C" Q_DECL_EXPORT
void ritual_set_14QUnicodeTables10Properties10emojiFlags(
    QUnicodeTables::Properties *self,
    ushort value) {
  self->emojiFlags = value;
}

//  reads the data member ushort QUnicodeTables::Properties::combiningClass
extern "C" Q_DECL_EXPORT
ushort ritual_get_14QUnicodeTables10Properties14combiningClass(
    QUnicodeTables::Properties *self) {
  return self->combiningClass;
}

//  writes the data member ushort QUnicodeTables::Properties::combiningClass
extern "C" Q_DECL_EXPORT
void ritual_set_14QUnicodeTables10Properties14combiningClass(
    QUnicodeTables::Properties *self,
    ushort value) {
  self->combiningClass = value;
}

//  reads the data member ushort QUnicodeTables::Properties::joining
extern "C" Q_DECL_EXPORT
ushort ritual_get_14QUnicodeTables10Properties7joining(
    QUnicodeTables::Properties *self) {
  return self->joining;
}

//  writes the data member ushort QUnicodeTables::Properties::joining
extern "C" Q_DECL_EXPORT
void ritual_set_14QUnicodeTables10Properties7joining(
    QUnicodeTables::Properties *self,
    ushort value) {
  self->joining = value;
}

//  reads the data member short QUnicodeTables::Properties::digitValue
extern "C" Q_DECL_EXPORT
short ritual_get_14QUnicodeTables10Properties10digitValue(
    QUnicodeTables::Properties *self) {
  return self->digitValue;
}

//  writes the data member short QUnicodeTables::Properties::digitValue
extern "C" Q_DECL_EXPORT
void ritual_set_14QUnicodeTables10Properties10digitValue(
    QUnicodeTables::Properties *self,
    short value) {
  self->digitValue = value;
}

//  reads the data member short QUnicodeTables::Properties::mirrorDiff
extern "C" Q_DECL_EXPORT
short ritual_get_14QUnicodeTables10Properties10mirrorDiff(
    QUnicodeTables::Properties *self) {
  return self->mirrorDiff;
}

//  writes the data member short QUnicodeTables::Properties::mirrorDiff
extern "C" Q_DECL_EXPORT
void ritual_set_14QUnicodeTables10Properties10mirrorDiff(
    QUnicodeTables::Properties *self,
    short value) {
  self->mirrorDiff = value;
}

//  reads the data member ushort QUnicodeTables::Properties::unicodeVersion
extern "C" Q_DECL_EXPORT
ushort ritual_get_14QUnicodeTables10Properties14unicodeVersion(
    QUnicodeTables::Properties *self) {
  return self->unicodeVersion;
}

//  writes the data member ushort QUnicodeTables::Properties::unicodeVersion
extern "C" Q_DECL_EXPORT
void ritual_set_14QUnicodeTables10Properties14unicodeVersion(
    QUnicodeTables::Properties *self,
    ushort value) {
  self->unicodeVersion = value;
}

//  reads the data member ushort QUnicodeTables::Properties::eastAsianWidth
extern "C" Q_DECL_EXPORT
ushort ritual_get_14QUnicodeTables10Properties14eastAsianWidth(
    QUnicodeTables::Properties *self) {
  return self->eastAsianWidth;
}

//  writes the data member ushort QUnicodeTables::Properties::eastAsianWidth
extern "C" Q_DECL_EXPORT
void ritual_set_14QUnicodeTables10Properties14eastAsianWidth(
    QUnicodeTables::Properties *self,
    ushort value) {
  self->eastAsianWidth = value;
}

//  reads the data member ushort QUnicodeTables::Properties::nfQuickCheck
extern "C" Q_DECL_EXPORT
ushort ritual_get_14QUnicodeTables10Properties12nfQuickCheck(
    QUnicodeTables::Properties *self) {
  return self->nfQuickCheck;
}

//  writes the data member ushort QUnicodeTables::Properties::nfQuickCheck
extern "C" Q_DECL_EXPORT
void ritual_set_14QUnicodeTables10Properties12nfQuickCheck(
    QUnicodeTables::Properties *self,
    ushort value) {
  self->nfQuickCheck = value;
}

//  reads the data member ushort QUnicodeTables::Properties::caseIndex
extern "C" Q_DECL_EXPORT
ushort ritual_get_14QUnicodeTables10Properties9caseIndex(
    QUnicodeTables::Properties *self) {
  return self->caseIndex;
}

//  writes the data member ushort QUnicodeTables::Properties::caseIndex
extern "C" Q_DECL_EXPORT
void ritual_set_14QUnicodeTables10Properties9caseIndex(
    QUnicodeTables::Properties *self,
    ushort value) {
  self->caseIndex = value;
}

//  reads the data member ushort
//      QUnicodeTables::Properties::graphemeBreakClass
extern "C" Q_DECL_EXPORT
ushort ritual_get_14QUnicodeTables10Properties18graphemeBreakClass(
    QUnicodeTables::Properties *self) {
  return self->graphemeBreakClass;
}

//  writes the data member ushort
//      QUnicodeTables::Properties::graphemeBreakClass
extern "C" Q_DECL_EXPORT
void ritual_set_14QUnicodeTables10Properties18graphemeBreakClass(
    QUnicodeTables::Properties *self,
    ushort value) {
  self->graphemeBreakClass = value;
}

//  reads the data member ushort QUnicodeTables::Properties::wordBreakClass
extern "C" Q_DECL_EXPORT
ushort ritual_get_14QUnicodeTables10Properties14wordBreakClass(
    QUnicodeTables::Properties *self) {
  return self->wordBreakClass;
}

//  writes the data member ushort QUnicodeTables::Properties::wordBreakClass
extern "C" Q_DECL_EXPORT
void ritual_set_14QUnicodeTables10Properties14wordBreakClass(
    QUnicodeTables::Properties *self,
    ushort value) {
  self->wordBreakClass = value;
}

//  reads the data member ushort QUnicodeTables::Properties::lineBreakClass
extern "C" Q_DECL_EXPORT
ushort ritual_get_14QUnicodeTables10Properties14lineBreakClass(
    QUnicodeTables::Properties *self) {
  return self->lineBreakClass;
}

//  writes the data member ushort QUnicodeTables::Properties::lineBreakClass
extern "C" Q_DECL_EXPORT
void ritual_set_14QUnicodeTables10Properties14lineBreakClass(
    QUnicodeTables::Properties *self,
    ushort value) {
  self->lineBreakClass = value;
}

//  reads the data member ushort
//      QUnicodeTables::Properties::sentenceBreakClass
extern "C" Q_DECL_EXPORT
ushort ritual_get_14QUnicodeTables10Properties18sentenceBreakClass(
    QUnicodeTables::Properties *self) {
  return self->sentenceBreakClass;
}

//  writes the data member ushort
//      QUnicodeTables::Properties::sentenceBreakClass
extern "C" Q_DECL_EXPORT
void ritual_set_14QUnicodeTables10Properties18sentenceBreakClass(
    QUnicodeTables::Properties *self,
    ushort value) {
  self->sentenceBreakClass = value;
}

//  reads the data member ushort QUnicodeTables::Properties::idnaStatus
extern "C" Q_DECL_EXPORT
ushort ritual_get_14QUnicodeTables10Properties10idnaStatus(
    QUnicodeTables::Properties *self) {
  return self->idnaStatus;
}

//  writes the data member ushort QUnicodeTables::Properties::idnaStatus
extern "C" Q_DECL_EXPORT
void ritual_set_14QUnicodeTables10Properties10idnaStatus(
    QUnicodeTables::Properties *self,
    ushort value) {
  self->idnaStatus = value;
}

//  reads the data member ushort QUnicodeTables::Properties::script
extern "C" Q_DECL_EXPORT
ushort ritual_get_14QUnicodeTables10Properties6script(
    QUnicodeTables::Properties *self) {
  return self->script;
}

//  writes the data member ushort QUnicodeTables::Properties::script
extern "C" Q_DECL_EXPORT
void ritual_set_14QUnicodeTables10Properties6script(
    QUnicodeTables::Properties *self,
    ushort value) {
  self->script = value;
}

//  reads the data member ushort QUnicodeTables::Properties::reserved
extern "C" Q_DECL_EXPORT
ushort ritual_get_14QUnicodeTables10Properties8reserved(
    QUnicodeTables::Properties *self) {
  return self->reserved;
}

//  writes the data member ushort QUnicodeTables::Properties::reserved
extern "C" Q_DECL_EXPORT
void ritual_set_14QUnicodeTables10Properties8reserved(
    QUnicodeTables::Properties *self,
    ushort value) {
  self->reserved = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QUnicodeTables::Properties, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QUnicodeTables_Properties() {
  return new QMetaType(QMetaType::fromType<QUnicodeTables::Properties>());
}
