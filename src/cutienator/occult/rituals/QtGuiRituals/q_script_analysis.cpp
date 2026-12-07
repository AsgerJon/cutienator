//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qtextengine_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qtextengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QScriptAnalysis::operator==(const QScriptAnalysis &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QScriptAnalysiseqERKS_(
    const QScriptAnalysis *self,
    const QScriptAnalysis *other) {
  return self->operator==(*other);
}

//  QScriptAnalysis::~QScriptAnalysis()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QScriptAnalysisD1Ev(QScriptAnalysis *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QScriptAnalysis::QScriptAnalysis()
extern "C" Q_DECL_EXPORT
QScriptAnalysis *ritual_ZN15QScriptAnalysisC1Ev() {
  return new QScriptAnalysis();
}

//  QScriptAnalysis::QScriptAnalysis(const QScriptAnalysis &other)
extern "C" Q_DECL_EXPORT
QScriptAnalysis *ritual_ZN15QScriptAnalysisC1ERKS_(
    const QScriptAnalysis *other) {
  return new QScriptAnalysis(*other);
}

//  reads the data member unsigned short QScriptAnalysis::script
extern "C" Q_DECL_EXPORT
unsigned short ritual_get_15QScriptAnalysis6script(QScriptAnalysis *self) {
  return self->script;
}

//  writes the data member unsigned short QScriptAnalysis::script
extern "C" Q_DECL_EXPORT
void ritual_set_15QScriptAnalysis6script(
    QScriptAnalysis *self,
    unsigned short value) {
  self->script = value;
}

//  reads the data member unsigned short QScriptAnalysis::flags
extern "C" Q_DECL_EXPORT
unsigned short ritual_get_15QScriptAnalysis5flags(QScriptAnalysis *self) {
  return self->flags;
}

//  writes the data member unsigned short QScriptAnalysis::flags
extern "C" Q_DECL_EXPORT
void ritual_set_15QScriptAnalysis5flags(
    QScriptAnalysis *self,
    unsigned short value) {
  self->flags = value;
}

//  reads the data member unsigned short QScriptAnalysis::bidiFlags
extern "C" Q_DECL_EXPORT
unsigned short ritual_get_15QScriptAnalysis9bidiFlags(
    QScriptAnalysis *self) {
  return self->bidiFlags;
}

//  writes the data member unsigned short QScriptAnalysis::bidiFlags
extern "C" Q_DECL_EXPORT
void ritual_set_15QScriptAnalysis9bidiFlags(
    QScriptAnalysis *self,
    unsigned short value) {
  self->bidiFlags = value;
}

//  reads the data member unsigned short QScriptAnalysis::bidiLevel
extern "C" Q_DECL_EXPORT
unsigned short ritual_get_15QScriptAnalysis9bidiLevel(
    QScriptAnalysis *self) {
  return self->bidiLevel;
}

//  writes the data member unsigned short QScriptAnalysis::bidiLevel
extern "C" Q_DECL_EXPORT
void ritual_set_15QScriptAnalysis9bidiLevel(
    QScriptAnalysis *self,
    unsigned short value) {
  self->bidiLevel = value;
}

//  reads the data member QChar::Direction QScriptAnalysis::bidiDirection
extern "C" Q_DECL_EXPORT
QChar::Direction ritual_get_15QScriptAnalysis13bidiDirection(
    QScriptAnalysis *self) {
  return self->bidiDirection;
}

//  writes the data member QChar::Direction QScriptAnalysis::bidiDirection
extern "C" Q_DECL_EXPORT
void ritual_set_15QScriptAnalysis13bidiDirection(
    QScriptAnalysis *self,
    QChar::Direction value) {
  self->bidiDirection = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QScriptAnalysis, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScriptAnalysis() {
  return new QMetaType(QMetaType::fromType<QScriptAnalysis>());
}
