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

//  QRhiGles2::Scratch::data32_t::~data32_t()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles27Scratch8data32_tD1Ev(
    QRhiGles2::Scratch::data32_t *self) {
  delete self;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(opengl)

//  QRhiGles2::Scratch::data32_t::data32_t()
extern "C" Q_DECL_EXPORT
QRhiGles2::Scratch::data32_t *ritual_ZN9QRhiGles27Scratch8data32_tC1Ev() {
  return new QRhiGles2::Scratch::data32_t();
}

//  QRhiGles2::Scratch::data32_t::data32_t(const QRhiGles2::Scratch::data32_t
//      &other)
extern "C" Q_DECL_EXPORT
QRhiGles2::Scratch::data32_t *ritual_ZN9QRhiGles27Scratch8data32_tC1ERKS1_(
    const QRhiGles2::Scratch::data32_t *other) {
  return new QRhiGles2::Scratch::data32_t(*other);
}

//  reads the data member float QRhiGles2::Scratch::data32_t::f
extern "C" Q_DECL_EXPORT
float ritual_get_9QRhiGles27Scratch8data32_t1f(
    QRhiGles2::Scratch::data32_t *self) {
  return self->f;
}

//  writes the data member float QRhiGles2::Scratch::data32_t::f
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles27Scratch8data32_t1f(
    QRhiGles2::Scratch::data32_t *self,
    float value) {
  self->f = value;
}

//  reads the data member qint32 QRhiGles2::Scratch::data32_t::i
extern "C" Q_DECL_EXPORT
qint32 ritual_get_9QRhiGles27Scratch8data32_t1i(
    QRhiGles2::Scratch::data32_t *self) {
  return self->i;
}

//  writes the data member qint32 QRhiGles2::Scratch::data32_t::i
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles27Scratch8data32_t1i(
    QRhiGles2::Scratch::data32_t *self,
    qint32 value) {
  self->i = value;
}

#endif  // QT_CONFIG(opengl)
