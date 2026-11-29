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

//  QRhiGles2::Scratch::~Scratch()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles27ScratchD1Ev(QRhiGles2::Scratch *self) {
  delete self;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(opengl)

//  QRhiGles2::Scratch::Scratch()
extern "C" Q_DECL_EXPORT
QRhiGles2::Scratch *ritual_ZN9QRhiGles27ScratchC1Ev() {
  return new QRhiGles2::Scratch();
}

//  QRhiGles2::Scratch::Scratch(const QRhiGles2::Scratch &other)
extern "C" Q_DECL_EXPORT
QRhiGles2::Scratch *ritual_ZN9QRhiGles27ScratchC1ERKS0_(
    const QRhiGles2::Scratch *other) {
  return new QRhiGles2::Scratch(*other);
}

#endif  // QT_CONFIG(opengl)
