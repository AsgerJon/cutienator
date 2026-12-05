//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qcoreevent.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qcoreevent.h>

//  QEvent::InputEventTag::InputEventTag()
extern "C" Q_DECL_EXPORT
QEvent::InputEventTag *ritual_ZN6QEvent13InputEventTagC1Ev() {
  return new QEvent::InputEventTag();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QEvent::InputEventTag::~InputEventTag()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QEvent13InputEventTagD1Ev(QEvent::InputEventTag *self) {
  delete self;
}
