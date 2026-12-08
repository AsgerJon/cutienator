//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4global_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4global_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::StackFrame::~StackFrame()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV410StackFrameD1Ev(QV4::StackFrame *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  QV4::StackFrame::StackFrame()
extern "C" Q_DECL_EXPORT
QV4::StackFrame *ritual_ZN3QV410StackFrameC1Ev() {
  return new QV4::StackFrame();
}

//  QV4::StackFrame::StackFrame(const QV4::StackFrame &other)
extern "C" Q_DECL_EXPORT
QV4::StackFrame *ritual_ZN3QV410StackFrameC1ERKS0_(
    const QV4::StackFrame *other) {
  return new QV4::StackFrame(*other);
}

//  reads the data member QString QV4::StackFrame::source
extern "C" Q_DECL_EXPORT
QString *ritual_get_3QV410StackFrame6source(QV4::StackFrame *self) {
  return new QString(self->source);
}

//  writes the data member QString QV4::StackFrame::source
extern "C" Q_DECL_EXPORT
void ritual_set_3QV410StackFrame6source(
    QV4::StackFrame *self,
    const QString *value) {
  self->source = *value;
}

//  reads the data member QString QV4::StackFrame::function
extern "C" Q_DECL_EXPORT
QString *ritual_get_3QV410StackFrame8function(QV4::StackFrame *self) {
  return new QString(self->function);
}

//  writes the data member QString QV4::StackFrame::function
extern "C" Q_DECL_EXPORT
void ritual_set_3QV410StackFrame8function(
    QV4::StackFrame *self,
    const QString *value) {
  self->function = *value;
}

//  reads the data member int QV4::StackFrame::line
extern "C" Q_DECL_EXPORT
int ritual_get_3QV410StackFrame4line(QV4::StackFrame *self) {
  return self->line;
}

//  writes the data member int QV4::StackFrame::line
extern "C" Q_DECL_EXPORT
void ritual_set_3QV410StackFrame4line(QV4::StackFrame *self, int value) {
  self->line = value;
}

//  reads the data member int QV4::StackFrame::column
extern "C" Q_DECL_EXPORT
int ritual_get_3QV410StackFrame6column(QV4::StackFrame *self) {
  return self->column;
}

//  writes the data member int QV4::StackFrame::column
extern "C" Q_DECL_EXPORT
void ritual_set_3QV410StackFrame6column(QV4::StackFrame *self, int value) {
  self->column = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::StackFrame, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_StackFrame() {
  return new QMetaType(QMetaType::fromType<QV4::StackFrame>());
}
