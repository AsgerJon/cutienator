//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvgfilter_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtSvg/6.12.0/QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/6.12.0/QtSvg/private/qsvgfilter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/6.12.0/QtSvg/private/qsvghelper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qimage.h>
#include <QtCore/qrect.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/6.12.0/QtSvg/private/qsvgstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>

//  A QSvgFeOffset that Python can take functions over in. Every QSvgFeOffset
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQSvgFeOffsetCall0)(const void *, int *);
typedef bool (*CuteQSvgFeOffsetCall1)(const void *, int *);
typedef bool (*CuteQSvgFeOffsetCall2)(const void *, const QPainter *, const QSvgExtraStates *, int *);
typedef bool (*CuteQSvgFeOffsetCall3)(const void *, int *);
class CuteQSvgFeOffset : public QSvgFeOffset {
public:
  using QSvgFeOffset::QSvgFeOffset;
  void *taken[4] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK8QSvgNode4typeEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QSvgFeFilterPrimitive19requiresSourceAlphaEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode18separateFillStrokeEPK8QPainterRK15QSvgExtraStates")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode22requiresGroupRenderingEv")) {
      taken[3] = call;
      return true;
    }
    return false;
  }

  //  Type QSvgFeOffset::type() const
  QSvgNode::Type type() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQSvgFeOffsetCall0 call = reinterpret_cast<CuteQSvgFeOffsetCall0>(taken[0]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSvgNode::Type>(given);
    }
    return QSvgFeOffset::type();
  }

  //  bool QSvgFeFilterPrimitive::requiresSourceAlpha() const
  bool requiresSourceAlpha() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQSvgFeOffsetCall1 call = reinterpret_cast<CuteQSvgFeOffsetCall1>(taken[1]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QSvgFeFilterPrimitive::requiresSourceAlpha();
  }

  //  bool QSvgNode::separateFillStroke(const QPainter *a0, const
  //      QSvgExtraStates &a1) const
  bool separateFillStroke(
      const QPainter *a0,
      const QSvgExtraStates &a1) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQSvgFeOffsetCall2 call = reinterpret_cast<CuteQSvgFeOffsetCall2>(taken[2]);
      bool given = call(this, a0, &a1, &handled);
      if (handled) return given;
    }
    return QSvgNode::separateFillStroke(a0, a1);
  }

  //  bool QSvgNode::requiresGroupRendering() const
  bool requiresGroupRendering() const override {
    if (taken[3]) {
      int handled = 0;
      CuteQSvgFeOffsetCall3 call = reinterpret_cast<CuteQSvgFeOffsetCall3>(taken[3]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QSvgNode::requiresGroupRendering();
  }
};

//  QSvgFeOffset::QSvgFeOffset(QSvgNode *parent, const QString &input, const
//      QString &result, const QSvgRectF &rect, qreal dx, qreal dy)
extern "C" Q_DECL_EXPORT
QSvgFeOffset *ritual_ZN12QSvgFeOffsetC1EP8QSvgNodeRK7QStringS4_RK9QSvgRectFdd(
    QSvgNode *parent,
    const QString *input,
    const QString *result,
    const QSvgRectF *rect,
    qreal dx,
    qreal dy) {
  return new CuteQSvgFeOffset(parent, *input, *result, *rect, dx, dy);
}

//  QSvgFeOffset::~QSvgFeOffset()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSvgFeOffsetD1Ev(QSvgFeOffset *self) {
  delete self;
}

//  Type QSvgFeOffset::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_ZNK12QSvgFeOffset4typeEv(const QSvgFeOffset *self) {
  return self->type();
}

//  QImage QSvgFeOffset::apply(const QMap<QString, QImage> &sources, QPainter
//      *p, const QRectF &itemBounds, const QRectF &filterBounds,
//      QtSvg::UnitTypes primitiveUnits, QtSvg::UnitTypes filterUnits) const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK12QSvgFeOffset5applyERK4QMapI7QString6QImageEP8QPainterRK6QRectFSA_N5QtSvg9UnitTypesESC_(
    const QSvgFeOffset *self,
    const QMap<QString, QImage> *sources,
    QPainter *p,
    const QRectF *itemBounds,
    const QRectF *filterBounds,
    QtSvg::UnitTypes primitiveUnits,
    QtSvg::UnitTypes filterUnits) {
  return new QImage(
      self->apply(
          *sources,
          p,
          *itemBounds,
          *filterBounds,
          primitiveUnits,
          filterUnits));
}

//  qreal QSvgFeOffset::dx() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK12QSvgFeOffset2dxEv(const QSvgFeOffset *self) {
  return self->dx();
}

//  qreal QSvgFeOffset::dy() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK12QSvgFeOffset2dyEv(const QSvgFeOffset *self) {
  return self->dy();
}

//  a Python function taken by a CuteQSvgFeOffset, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgFeOffset(
    QSvgFeOffset *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSvgFeOffset *>(self)->take(key, call);
}

//  Type QSvgFeOffset::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_own_ZNK12QSvgFeOffset4typeEv(
    const QSvgFeOffset *self) {
  return self->QSvgFeOffset::type();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member qreal QSvgFeOffset::m_dx
extern "C" Q_DECL_EXPORT
qreal ritual_get_12QSvgFeOffset4m_dx(QSvgFeOffset *self) {
  return self->m_dx;
}

//  writes the data member qreal QSvgFeOffset::m_dx
extern "C" Q_DECL_EXPORT
void ritual_set_12QSvgFeOffset4m_dx(QSvgFeOffset *self, qreal value) {
  self->m_dx = value;
}

//  reads the data member qreal QSvgFeOffset::m_dy
extern "C" Q_DECL_EXPORT
qreal ritual_get_12QSvgFeOffset4m_dy(QSvgFeOffset *self) {
  return self->m_dy;
}

//  writes the data member qreal QSvgFeOffset::m_dy
extern "C" Q_DECL_EXPORT
void ritual_set_12QSvgFeOffset4m_dy(QSvgFeOffset *self, qreal value) {
  self->m_dy = value;
}
