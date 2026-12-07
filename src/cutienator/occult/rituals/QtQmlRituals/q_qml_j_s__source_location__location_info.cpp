//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmljssourcelocation_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmljssourcelocation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlJS::SourceLocation::LocationInfo::LocationInfo()
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation::LocationInfo *ritual_ZN6QQmlJS14SourceLocation12LocationInfoC1Ev() {
  return new QQmlJS::SourceLocation::LocationInfo();
}

//  reads the data member quint32
//      QQmlJS::SourceLocation::LocationInfo::offset
extern "C" Q_DECL_EXPORT
quint32 ritual_get_6QQmlJS14SourceLocation12LocationInfo6offset(
    QQmlJS::SourceLocation::LocationInfo *self) {
  return self->offset;
}

//  writes the data member quint32
//      QQmlJS::SourceLocation::LocationInfo::offset
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS14SourceLocation12LocationInfo6offset(
    QQmlJS::SourceLocation::LocationInfo *self,
    quint32 value) {
  self->offset = value;
}

//  reads the data member quint32
//      QQmlJS::SourceLocation::LocationInfo::startLine
extern "C" Q_DECL_EXPORT
quint32 ritual_get_6QQmlJS14SourceLocation12LocationInfo9startLine(
    QQmlJS::SourceLocation::LocationInfo *self) {
  return self->startLine;
}

//  writes the data member quint32
//      QQmlJS::SourceLocation::LocationInfo::startLine
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS14SourceLocation12LocationInfo9startLine(
    QQmlJS::SourceLocation::LocationInfo *self,
    quint32 value) {
  self->startLine = value;
}

//  reads the data member quint32
//      QQmlJS::SourceLocation::LocationInfo::startColumn
extern "C" Q_DECL_EXPORT
quint32 ritual_get_6QQmlJS14SourceLocation12LocationInfo11startColumn(
    QQmlJS::SourceLocation::LocationInfo *self) {
  return self->startColumn;
}

//  writes the data member quint32
//      QQmlJS::SourceLocation::LocationInfo::startColumn
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS14SourceLocation12LocationInfo11startColumn(
    QQmlJS::SourceLocation::LocationInfo *self,
    quint32 value) {
  self->startColumn = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQmlJS::SourceLocation::LocationInfo::~LocationInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS14SourceLocation12LocationInfoD1Ev(
    QQmlJS::SourceLocation::LocationInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJS::SourceLocation::LocationInfo, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJS_SourceLocation_LocationInfo() {
  return new QMetaType(QMetaType::fromType<QQmlJS::SourceLocation::LocationInfo>());
}
