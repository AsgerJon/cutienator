//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhigles2_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(opengl)
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qrhigles2_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QGles2CommandBuffer::Command::~Command()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QGles2CommandBuffer7CommandD1Ev(
    QGles2CommandBuffer::Command *self) {
  delete self;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(opengl)

//  QGles2CommandBuffer::Command::Command()
extern "C" Q_DECL_EXPORT
QGles2CommandBuffer::Command *ritual_ZN19QGles2CommandBuffer7CommandC1Ev() {
  return new QGles2CommandBuffer::Command();
}

//  QGles2CommandBuffer::Command::Command(const QGles2CommandBuffer::Command
//      &other)
extern "C" Q_DECL_EXPORT
QGles2CommandBuffer::Command *ritual_ZN19QGles2CommandBuffer7CommandC1ERKS0_(
    const QGles2CommandBuffer::Command *other) {
  return new QGles2CommandBuffer::Command(*other);
}

//  reads the data member Cmd QGles2CommandBuffer::Command::cmd
extern "C" Q_DECL_EXPORT
QGles2CommandBuffer::Command::Cmd ritual_get_19QGles2CommandBuffer7Command3cmd(
    QGles2CommandBuffer::Command *self) {
  return self->cmd;
}

//  writes the data member Cmd QGles2CommandBuffer::Command::cmd
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer7Command3cmd(
    QGles2CommandBuffer::Command *self,
    QGles2CommandBuffer::Command::Cmd value) {
  self->cmd = value;
}

#endif  // QT_CONFIG(opengl)
