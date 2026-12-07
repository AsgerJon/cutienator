//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qwidgetlinecontrol_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(lineedit)
#if QT_CONFIG(lineedit)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qwidgetlinecontrol_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qchar.h>

//  QWidgetLineControl::Command::Command(CommandType t, int p, QChar c, int
//      ss, int se)
extern "C" Q_DECL_EXPORT
QWidgetLineControl::Command *ritual_ZN18QWidgetLineControl7CommandC1ENS_11CommandTypeEi5QCharii(
    QWidgetLineControl::CommandType t,
    int p,
    const QChar *c,
    int ss,
    int se) {
  return new QWidgetLineControl::Command(t, p, *c, ss, se);
}

//  reads the data member uint QWidgetLineControl::Command::type
extern "C" Q_DECL_EXPORT
uint ritual_get_18QWidgetLineControl7Command4type(
    QWidgetLineControl::Command *self) {
  return self->type;
}

//  writes the data member uint QWidgetLineControl::Command::type
extern "C" Q_DECL_EXPORT
void ritual_set_18QWidgetLineControl7Command4type(
    QWidgetLineControl::Command *self,
    uint value) {
  self->type = value;
}

//  reads the data member QChar QWidgetLineControl::Command::uc
extern "C" Q_DECL_EXPORT
QChar *ritual_get_18QWidgetLineControl7Command2uc(
    QWidgetLineControl::Command *self) {
  return &self->uc;
}

//  writes the data member QChar QWidgetLineControl::Command::uc
extern "C" Q_DECL_EXPORT
void ritual_set_18QWidgetLineControl7Command2uc(
    QWidgetLineControl::Command *self,
    const QChar *value) {
  self->uc = *value;
}

//  reads the data member int QWidgetLineControl::Command::pos
extern "C" Q_DECL_EXPORT
int ritual_get_18QWidgetLineControl7Command3pos(
    QWidgetLineControl::Command *self) {
  return self->pos;
}

//  writes the data member int QWidgetLineControl::Command::pos
extern "C" Q_DECL_EXPORT
void ritual_set_18QWidgetLineControl7Command3pos(
    QWidgetLineControl::Command *self,
    int value) {
  self->pos = value;
}

//  reads the data member int QWidgetLineControl::Command::selStart
extern "C" Q_DECL_EXPORT
int ritual_get_18QWidgetLineControl7Command8selStart(
    QWidgetLineControl::Command *self) {
  return self->selStart;
}

//  writes the data member int QWidgetLineControl::Command::selStart
extern "C" Q_DECL_EXPORT
void ritual_set_18QWidgetLineControl7Command8selStart(
    QWidgetLineControl::Command *self,
    int value) {
  self->selStart = value;
}

//  reads the data member int QWidgetLineControl::Command::selEnd
extern "C" Q_DECL_EXPORT
int ritual_get_18QWidgetLineControl7Command6selEnd(
    QWidgetLineControl::Command *self) {
  return self->selEnd;
}

//  writes the data member int QWidgetLineControl::Command::selEnd
extern "C" Q_DECL_EXPORT
void ritual_set_18QWidgetLineControl7Command6selEnd(
    QWidgetLineControl::Command *self,
    int value) {
  self->selEnd = value;
}

#endif  // QT_CONFIG(lineedit)
#endif  // QT_CONFIG(lineedit)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(lineedit)
#if QT_CONFIG(lineedit)

//  QWidgetLineControl::Command::~Command()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QWidgetLineControl7CommandD1Ev(
    QWidgetLineControl::Command *self) {
  delete self;
}

#endif  // QT_CONFIG(lineedit)
#endif  // QT_CONFIG(lineedit)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(lineedit)
#if QT_CONFIG(lineedit)

//  the QMetaType of QWidgetLineControl::Command, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWidgetLineControl_Command() {
  return new QMetaType(QMetaType::fromType<QWidgetLineControl::Command>());
}

#endif  // QT_CONFIG(lineedit)
#endif  // QT_CONFIG(lineedit)
