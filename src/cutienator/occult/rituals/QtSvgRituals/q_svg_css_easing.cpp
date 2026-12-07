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
#include <cstring>

//  A QSvgCssEasing that Python can take functions over in. Every QSvgCssEasing
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef qreal (*CuteQSvgCssEasingCall0)(const void *, qreal, int *);
class CuteQSvgCssEasing : public QSvgCssEasing {
public:
  using QSvgCssEasing::QSvgCssEasing;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK19QSvgEasingInterface8progressEd")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  qreal QSvgEasingInterface::progress(qreal t) const
  qreal progress(qreal t) const override {
    if (taken[0]) {
      int handled = 0;
      CuteQSvgCssEasingCall0 call = reinterpret_cast<CuteQSvgCssEasingCall0>(taken[0]);
      qreal given = call(this, t, &handled);
      if (handled) return given;
    }
    return {};
  }
};

//  QSvgCssEasing::QSvgCssEasing(QSvgCssValues::EasingFunction
//      easingFunction)
extern "C" Q_DECL_EXPORT
QSvgCssEasing *ritual_ZN13QSvgCssEasingC1EN13QSvgCssValues14EasingFunctionE(
    QSvgCssValues::EasingFunction easingFunction) {
  return new CuteQSvgCssEasing(easingFunction);
}

//  QSvgCssEasing::~QSvgCssEasing()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSvgCssEasingD1Ev(QSvgCssEasing *self) {
  delete self;
}

//  QSvgCssValues::EasingFunction QSvgCssEasing::easingFunction() const
extern "C" Q_DECL_EXPORT
QSvgCssValues::EasingFunction ritual_ZNK13QSvgCssEasing14easingFunctionEv(
    const QSvgCssEasing *self) {
  return self->easingFunction();
}

//  a Python function taken by a CuteQSvgCssEasing, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgCssEasing(
    QSvgCssEasing *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSvgCssEasing *>(self)->take(key, call);
}

#endif  // QT_CONFIG(cssparser)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(cssparser)

//  reads the data member QSvgCssValues::EasingFunction
//      QSvgCssEasing::m_easingFunction
extern "C" Q_DECL_EXPORT
QSvgCssValues::EasingFunction ritual_get_13QSvgCssEasing16m_easingFunction(
    QSvgCssEasing *self) {
  return self->m_easingFunction;
}

//  writes the data member QSvgCssValues::EasingFunction
//      QSvgCssEasing::m_easingFunction
extern "C" Q_DECL_EXPORT
void ritual_set_13QSvgCssEasing16m_easingFunction(
    QSvgCssEasing *self,
    QSvgCssValues::EasingFunction value) {
  self->m_easingFunction = value;
}

#endif  // QT_CONFIG(cssparser)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(cssparser)

//  the QMetaType of QSvgCssEasing, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgCssEasing() {
  return new QMetaType(QMetaType::fromType<QSvgCssEasing>());
}

#endif  // QT_CONFIG(cssparser)
