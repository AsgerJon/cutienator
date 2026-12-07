//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvgpaintserver_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgpaintserver_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qbrush.h>
#include <cstring>

//  A QSvgPatternPaint that Python can take functions over in. Every QSvgPatternPaint
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQSvgPatternPaintCall0)(const void *, int *);
typedef const QBrush * (*CuteQSvgPatternPaintCall1)(const void *, QPainter *, const QSvgNode *, QSvgExtraStates *, int *);
class CuteQSvgPatternPaint : public QSvgPatternPaint {
public:
  using QSvgPatternPaint::QSvgPatternPaint;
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

  //  Type QSvgPatternPaint::type() const
  QSvgPaintServer::Type type() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQSvgPatternPaintCall0 call = reinterpret_cast<CuteQSvgPatternPaintCall0>(taken[0]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSvgPaintServer::Type>(given);
    }
    return QSvgPatternPaint::type();
  }

  //  QBrush QSvgPatternPaint::brush(QPainter *a0, const QSvgNode *a1,
  //      QSvgExtraStates &a2)
  QBrush brush(
      QPainter *a0,
      const QSvgNode *a1,
      QSvgExtraStates &a2) override {
    if (taken[1]) {
      int handled = 0;
      CuteQSvgPatternPaintCall1 call = reinterpret_cast<CuteQSvgPatternPaintCall1>(taken[1]);
      const QBrush * given = call(this, a0, a1, &a2, &handled);
      if (handled && given) return *given;
    }
    return QSvgPatternPaint::brush(a0, a1, a2);
  }
};

//  QSvgPatternPaint::QSvgPatternPaint(QSvgPattern *pattern)
extern "C" Q_DECL_EXPORT
QSvgPatternPaint *ritual_ZN16QSvgPatternPaintC1EP11QSvgPattern(
    QSvgPattern *pattern) {
  return new CuteQSvgPatternPaint(pattern);
}

//  QSvgPatternPaint::~QSvgPatternPaint()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSvgPatternPaintD1Ev(QSvgPatternPaint *self) {
  delete self;
}

//  Type QSvgPatternPaint::type() const
extern "C" Q_DECL_EXPORT
QSvgPaintServer::Type ritual_ZNK16QSvgPatternPaint4typeEv(
    const QSvgPatternPaint *self) {
  return self->type();
}

//  QBrush QSvgPatternPaint::brush(QPainter *a0, const QSvgNode *a1,
//      QSvgExtraStates &a2)
extern "C" Q_DECL_EXPORT
QBrush *ritual_ZN16QSvgPatternPaint5brushEP8QPainterPK8QSvgNodeR15QSvgExtraStates(
    QSvgPatternPaint *self,
    QPainter *a0,
    const QSvgNode *a1,
    QSvgExtraStates *a2) {
  return new QBrush(self->brush(a0, a1, *a2));
}

//  QSvgPattern *QSvgPatternPaint::patternNode()
extern "C" Q_DECL_EXPORT
QSvgPattern *ritual_ZN16QSvgPatternPaint11patternNodeEv(
    QSvgPatternPaint *self) {
  return self->patternNode();
}

//  a Python function taken by a CuteQSvgPatternPaint, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgPatternPaint(
    QSvgPatternPaint *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSvgPatternPaint *>(self)->take(key, call);
}

//  Type QSvgPatternPaint::type() const
extern "C" Q_DECL_EXPORT
QSvgPaintServer::Type ritual_own_ZNK16QSvgPatternPaint4typeEv(
    const QSvgPatternPaint *self) {
  return self->QSvgPatternPaint::type();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qrect.h>

//  reads the data member QSvgPattern * QSvgPatternPaint::m_pattern
extern "C" Q_DECL_EXPORT
QSvgPattern *ritual_get_16QSvgPatternPaint9m_pattern(
    QSvgPatternPaint *self) {
  return self->m_pattern;
}

//  writes the data member QSvgPattern * QSvgPatternPaint::m_pattern
extern "C" Q_DECL_EXPORT
void ritual_set_16QSvgPatternPaint9m_pattern(
    QSvgPatternPaint *self,
    QSvgPattern *value) {
  self->m_pattern = value;
}

//  reads the data member QRectF QSvgPatternPaint::m_parentBound
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_16QSvgPatternPaint13m_parentBound(
    QSvgPatternPaint *self) {
  return &self->m_parentBound;
}

//  writes the data member QRectF QSvgPatternPaint::m_parentBound
extern "C" Q_DECL_EXPORT
void ritual_set_16QSvgPatternPaint13m_parentBound(
    QSvgPatternPaint *self,
    const QRectF *value) {
  self->m_parentBound = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QBrush QSvgPatternPaint::brush(QPainter *a0, const QSvgNode *a1,
//      QSvgExtraStates &a2)
extern "C" Q_DECL_EXPORT
QBrush *ritual_own_ZN16QSvgPatternPaint5brushEP8QPainterPK8QSvgNodeR15QSvgExtraStates(
    QSvgPatternPaint *self,
    QPainter *a0,
    const QSvgNode *a1,
    QSvgExtraStates *a2) {
  return new QBrush(self->QSvgPatternPaint::brush(a0, a1, *a2));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgPatternPaint, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgPatternPaint() {
  return new QMetaType(QMetaType::fromType<QSvgPatternPaint>());
}
