//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvgpaintserver_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgpaintserver_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qcolor.h>
#include <QtGui/qbrush.h>
#include <cstring>

//  A QSvgSolidColorPaint that Python can take functions over in. Every QSvgSolidColorPaint
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQSvgSolidColorPaintCall0)(const void *, int *);
typedef const QBrush * (*CuteQSvgSolidColorPaintCall1)(const void *, QPainter *, const QSvgNode *, QSvgExtraStates *, int *);
class CuteQSvgSolidColorPaint : public QSvgSolidColorPaint {
public:
  using QSvgSolidColorPaint::QSvgSolidColorPaint;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK15QSvgPaintServer4typeEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QSvgPaintServer5brushEP8QPainterPK8QSvgNodeR15QSvgExtraStates")) {
      taken[1] = call;
      return true;
    }
    return false;
  }

  //  Type QSvgSolidColorPaint::type() const
  QSvgPaintServer::Type type() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQSvgSolidColorPaintCall0 call = reinterpret_cast<CuteQSvgSolidColorPaintCall0>(taken[0]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSvgPaintServer::Type>(given);
    }
    return QSvgSolidColorPaint::type();
  }

  //  QBrush QSvgSolidColorPaint::brush(QPainter *a0, const QSvgNode *a1,
  //      QSvgExtraStates &a2)
  QBrush brush(
      QPainter *a0,
      const QSvgNode *a1,
      QSvgExtraStates &a2) override {
    if (taken[1]) {
      int handled = 0;
      CuteQSvgSolidColorPaintCall1 call = reinterpret_cast<CuteQSvgSolidColorPaintCall1>(taken[1]);
      const QBrush * given = call(this, a0, a1, &a2, &handled);
      if (handled && given) return *given;
    }
    return QSvgSolidColorPaint::brush(a0, a1, a2);
  }
};

//  QSvgSolidColorPaint::QSvgSolidColorPaint(const QColor &color)
extern "C" Q_DECL_EXPORT
QSvgSolidColorPaint *ritual_ZN19QSvgSolidColorPaintC1ERK6QColor(
    const QColor *color) {
  return new CuteQSvgSolidColorPaint(*color);
}

//  QSvgSolidColorPaint::~QSvgSolidColorPaint()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSvgSolidColorPaintD1Ev(QSvgSolidColorPaint *self) {
  delete self;
}

//  Type QSvgSolidColorPaint::type() const
extern "C" Q_DECL_EXPORT
QSvgPaintServer::Type ritual_ZNK19QSvgSolidColorPaint4typeEv(
    const QSvgSolidColorPaint *self) {
  return self->type();
}

//  const QColor &QSvgSolidColorPaint::qcolor() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK19QSvgSolidColorPaint6qcolorEv(
    const QSvgSolidColorPaint *self) {
  return new QColor(self->qcolor());
}

//  QBrush QSvgSolidColorPaint::brush(QPainter *a0, const QSvgNode *a1,
//      QSvgExtraStates &a2)
extern "C" Q_DECL_EXPORT
QBrush *ritual_ZN19QSvgSolidColorPaint5brushEP8QPainterPK8QSvgNodeR15QSvgExtraStates(
    QSvgSolidColorPaint *self,
    QPainter *a0,
    const QSvgNode *a1,
    QSvgExtraStates *a2) {
  return new QBrush(self->brush(a0, a1, *a2));
}

//  a Python function taken by a CuteQSvgSolidColorPaint, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgSolidColorPaint(
    QSvgSolidColorPaint *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSvgSolidColorPaint *>(self)->take(key, call);
}

//  Type QSvgSolidColorPaint::type() const
extern "C" Q_DECL_EXPORT
QSvgPaintServer::Type ritual_own_ZNK19QSvgSolidColorPaint4typeEv(
    const QSvgSolidColorPaint *self) {
  return self->QSvgSolidColorPaint::type();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qpen.h>

//  reads the data member QColor QSvgSolidColorPaint::m_solidColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_19QSvgSolidColorPaint12m_solidColor(
    QSvgSolidColorPaint *self) {
  return &self->m_solidColor;
}

//  writes the data member QColor QSvgSolidColorPaint::m_solidColor
extern "C" Q_DECL_EXPORT
void ritual_set_19QSvgSolidColorPaint12m_solidColor(
    QSvgSolidColorPaint *self,
    const QColor *value) {
  self->m_solidColor = *value;
}

//  reads the data member QBrush QSvgSolidColorPaint::m_oldFill
extern "C" Q_DECL_EXPORT
QBrush *ritual_get_19QSvgSolidColorPaint9m_oldFill(
    QSvgSolidColorPaint *self) {
  return &self->m_oldFill;
}

//  writes the data member QBrush QSvgSolidColorPaint::m_oldFill
extern "C" Q_DECL_EXPORT
void ritual_set_19QSvgSolidColorPaint9m_oldFill(
    QSvgSolidColorPaint *self,
    const QBrush *value) {
  self->m_oldFill = *value;
}

//  reads the data member QPen QSvgSolidColorPaint::m_oldStroke
extern "C" Q_DECL_EXPORT
QPen *ritual_get_19QSvgSolidColorPaint11m_oldStroke(
    QSvgSolidColorPaint *self) {
  return &self->m_oldStroke;
}

//  writes the data member QPen QSvgSolidColorPaint::m_oldStroke
extern "C" Q_DECL_EXPORT
void ritual_set_19QSvgSolidColorPaint11m_oldStroke(
    QSvgSolidColorPaint *self,
    const QPen *value) {
  self->m_oldStroke = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QBrush QSvgSolidColorPaint::brush(QPainter *a0, const QSvgNode *a1,
//      QSvgExtraStates &a2)
extern "C" Q_DECL_EXPORT
QBrush *ritual_own_ZN19QSvgSolidColorPaint5brushEP8QPainterPK8QSvgNodeR15QSvgExtraStates(
    QSvgSolidColorPaint *self,
    QPainter *a0,
    const QSvgNode *a1,
    QSvgExtraStates *a2) {
  return new QBrush(self->QSvgSolidColorPaint::brush(a0, a1, *a2));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgSolidColorPaint, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgSolidColorPaint() {
  return new QMetaType(QMetaType::fromType<QSvgSolidColorPaint>());
}
