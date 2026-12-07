//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvgcsseasing_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtSvg/qtsvgglobal.h>
#include <QtSvg/private/qtsvgglobal_p.h>
#if QT_CONFIG(cssparser)
#include <QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgcsseasing_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>
#include <cstring>

//  A QSvgCssCubicBezierEasing that Python can take functions over in. Every QSvgCssCubicBezierEasing
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef qreal (*CuteQSvgCssCubicBezierEasingCall0)(const void *, qreal, int *);
class CuteQSvgCssCubicBezierEasing : public QSvgCssCubicBezierEasing {
public:
  using QSvgCssCubicBezierEasing::QSvgCssCubicBezierEasing;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK19QSvgEasingInterface8progressEd")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  qreal QSvgCssCubicBezierEasing::progress(qreal t) const
  qreal progress(qreal t) const override {
    if (taken[0]) {
      int handled = 0;
      CuteQSvgCssCubicBezierEasingCall0 call = reinterpret_cast<CuteQSvgCssCubicBezierEasingCall0>(taken[0]);
      qreal given = call(this, t, &handled);
      if (handled) return given;
    }
    return QSvgCssCubicBezierEasing::progress(t);
  }
};

//  QSvgCssCubicBezierEasing::QSvgCssCubicBezierEasing(QSvgCssValues::EasingF
//      unction easingFunction, QPointF c1, QPointF c2)
extern "C" Q_DECL_EXPORT
QSvgCssCubicBezierEasing *ritual_ZN24QSvgCssCubicBezierEasingC1EN13QSvgCssValues14EasingFunctionE7QPointFS2_(
    QSvgCssValues::EasingFunction easingFunction,
    const QPointF *c1,
    const QPointF *c2) {
  return new CuteQSvgCssCubicBezierEasing(easingFunction, *c1, *c2);
}

//  QSvgCssCubicBezierEasing::~QSvgCssCubicBezierEasing()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QSvgCssCubicBezierEasingD1Ev(
    QSvgCssCubicBezierEasing *self) {
  delete self;
}

//  qreal QSvgCssCubicBezierEasing::progress(qreal t) const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK24QSvgCssCubicBezierEasing8progressEd(
    const QSvgCssCubicBezierEasing *self,
    qreal t) {
  return self->progress(t);
}

//  QPointF QSvgCssCubicBezierEasing::c1() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK24QSvgCssCubicBezierEasing2c1Ev(
    const QSvgCssCubicBezierEasing *self) {
  return new QPointF(self->c1());
}

//  QPointF QSvgCssCubicBezierEasing::c2() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK24QSvgCssCubicBezierEasing2c2Ev(
    const QSvgCssCubicBezierEasing *self) {
  return new QPointF(self->c2());
}

//  a Python function taken by a CuteQSvgCssCubicBezierEasing, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgCssCubicBezierEasing(
    QSvgCssCubicBezierEasing *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSvgCssCubicBezierEasing *>(self)->take(key, call);
}

//  qreal QSvgCssCubicBezierEasing::progress(qreal t) const
extern "C" Q_DECL_EXPORT
qreal ritual_own_ZNK24QSvgCssCubicBezierEasing8progressEd(
    const QSvgCssCubicBezierEasing *self,
    qreal t) {
  return self->QSvgCssCubicBezierEasing::progress(t);
}

#endif  // QT_CONFIG(cssparser)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(cssparser)
#include <QtCore/qeasingcurve.h>

//  reads the data member QEasingCurve
//      QSvgCssCubicBezierEasing::m_easingCurve
extern "C" Q_DECL_EXPORT
QEasingCurve *ritual_get_24QSvgCssCubicBezierEasing13m_easingCurve(
    QSvgCssCubicBezierEasing *self) {
  return &self->m_easingCurve;
}

//  writes the data member QEasingCurve
//      QSvgCssCubicBezierEasing::m_easingCurve
extern "C" Q_DECL_EXPORT
void ritual_set_24QSvgCssCubicBezierEasing13m_easingCurve(
    QSvgCssCubicBezierEasing *self,
    const QEasingCurve *value) {
  self->m_easingCurve = *value;
}

//  reads the data member QPointF QSvgCssCubicBezierEasing::m_c1
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_24QSvgCssCubicBezierEasing4m_c1(
    QSvgCssCubicBezierEasing *self) {
  return &self->m_c1;
}

//  writes the data member QPointF QSvgCssCubicBezierEasing::m_c1
extern "C" Q_DECL_EXPORT
void ritual_set_24QSvgCssCubicBezierEasing4m_c1(
    QSvgCssCubicBezierEasing *self,
    const QPointF *value) {
  self->m_c1 = *value;
}

//  reads the data member QPointF QSvgCssCubicBezierEasing::m_c2
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_24QSvgCssCubicBezierEasing4m_c2(
    QSvgCssCubicBezierEasing *self) {
  return &self->m_c2;
}

//  writes the data member QPointF QSvgCssCubicBezierEasing::m_c2
extern "C" Q_DECL_EXPORT
void ritual_set_24QSvgCssCubicBezierEasing4m_c2(
    QSvgCssCubicBezierEasing *self,
    const QPointF *value) {
  self->m_c2 = *value;
}

#endif  // QT_CONFIG(cssparser)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(cssparser)

//  the QMetaType of QSvgCssCubicBezierEasing, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgCssCubicBezierEasing() {
  return new QMetaType(QMetaType::fromType<QSvgCssCubicBezierEasing>());
}

#endif  // QT_CONFIG(cssparser)
