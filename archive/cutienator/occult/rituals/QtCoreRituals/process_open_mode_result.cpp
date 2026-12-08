//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qfsfileengine_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if !defined(QT_NO_FSFILEENGINE)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qfsfileengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  ProcessOpenModeResult::~ProcessOpenModeResult()
extern "C" Q_DECL_EXPORT
void ritual_ZN21ProcessOpenModeResultD1Ev(ProcessOpenModeResult *self) {
  delete self;
}

#endif  // !defined(QT_NO_FSFILEENGINE)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_FSFILEENGINE)
#include <QtCore/qstring.h>

//  ProcessOpenModeResult::ProcessOpenModeResult()
extern "C" Q_DECL_EXPORT
ProcessOpenModeResult *ritual_ZN21ProcessOpenModeResultC1Ev() {
  return new ProcessOpenModeResult();
}

//  ProcessOpenModeResult::ProcessOpenModeResult(const ProcessOpenModeResult
//      &other)
extern "C" Q_DECL_EXPORT
ProcessOpenModeResult *ritual_ZN21ProcessOpenModeResultC1ERKS_(
    const ProcessOpenModeResult *other) {
  return new ProcessOpenModeResult(*other);
}

//  reads the data member bool ProcessOpenModeResult::ok
extern "C" Q_DECL_EXPORT
bool ritual_get_21ProcessOpenModeResult2ok(ProcessOpenModeResult *self) {
  return self->ok;
}

//  writes the data member bool ProcessOpenModeResult::ok
extern "C" Q_DECL_EXPORT
void ritual_set_21ProcessOpenModeResult2ok(
    ProcessOpenModeResult *self,
    bool value) {
  self->ok = value;
}

//  reads the data member QIODevice::OpenMode ProcessOpenModeResult::openMode
extern "C" Q_DECL_EXPORT
int ritual_get_21ProcessOpenModeResult8openMode(
    ProcessOpenModeResult *self) {
  return static_cast<int>(self->openMode.toInt());
}

//  writes the data member QIODevice::OpenMode
//      ProcessOpenModeResult::openMode
extern "C" Q_DECL_EXPORT
void ritual_set_21ProcessOpenModeResult8openMode(
    ProcessOpenModeResult *self,
    int value) {
  self->openMode = QFlags<QIODeviceBase::OpenModeFlag>::fromInt(value);
}

//  reads the data member QString ProcessOpenModeResult::error
extern "C" Q_DECL_EXPORT
QString *ritual_get_21ProcessOpenModeResult5error(
    ProcessOpenModeResult *self) {
  return new QString(self->error);
}

//  writes the data member QString ProcessOpenModeResult::error
extern "C" Q_DECL_EXPORT
void ritual_set_21ProcessOpenModeResult5error(
    ProcessOpenModeResult *self,
    const QString *value) {
  self->error = *value;
}

#endif  // !defined(QT_NO_FSFILEENGINE)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_FSFILEENGINE)

//  the QMetaType of ProcessOpenModeResult, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_ProcessOpenModeResult() {
  return new QMetaType(QMetaType::fromType<ProcessOpenModeResult>());
}

#endif  // !defined(QT_NO_FSFILEENGINE)
