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

//  A QSvgFeBlend that Python can take functions over in. Every QSvgFeBlend
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQSvgFeBlendCall0)(const void *, int *);
typedef bool (*CuteQSvgFeBlendCall1)(const void *, int *);
typedef void (*CuteQSvgFeBlendCall2)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgFeBlendCall3)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgFeBlendCall4)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgFeBlendCall5)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgFeBlendCall6)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgFeBlendCall7)(const void *, const QPainter *, const QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgFeBlendCall8)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgFeBlendCall9)(const void *, int *);
class CuteQSvgFeBlend : public QSvgFeBlend {
public:
  using QSvgFeBlend::QSvgFeBlend;
  void *taken[10] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK8QSvgNode4typeEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QSvgFeFilterPrimitive19requiresSourceAlphaEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8QSvgNode11drawCommandEP8QPainterR15QSvgExtraStates")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode14shouldDrawNodeEP8QPainterR15QSvgExtraStates")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode18internalFastBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode14internalBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode23decoratedInternalBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode18separateFillStrokeEPK8QPainterRK15QSvgExtraStates")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode15decoratedBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode22requiresGroupRenderingEv")) {
      taken[9] = call;
      return true;
    }
    return false;
  }

  //  Type QSvgFeBlend::type() const
  QSvgNode::Type type() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQSvgFeBlendCall0 call = reinterpret_cast<CuteQSvgFeBlendCall0>(taken[0]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSvgNode::Type>(given);
    }
    return QSvgFeBlend::type();
  }

  //  bool QSvgFeBlend::requiresSourceAlpha() const
  bool requiresSourceAlpha() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQSvgFeBlendCall1 call = reinterpret_cast<CuteQSvgFeBlendCall1>(taken[1]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QSvgFeBlend::requiresSourceAlpha();
  }

  //  void QSvgFeFilterPrimitive::drawCommand(QPainter *a0, QSvgExtraStates
  //      &a1)
  void drawCommand(QPainter *a0, QSvgExtraStates &a1) override {
    if (taken[2]) {
      int handled = 0;
      CuteQSvgFeBlendCall2 call = reinterpret_cast<CuteQSvgFeBlendCall2>(taken[2]);
      call(this, a0, &a1, &handled);
      if (handled) return;
    }
    QSvgFeFilterPrimitive::drawCommand(a0, a1);
  }

  //  bool QSvgFeFilterPrimitive::shouldDrawNode(QPainter *a0,
  //      QSvgExtraStates &a1) const
  bool shouldDrawNode(QPainter *a0, QSvgExtraStates &a1) const override {
    if (taken[3]) {
      int handled = 0;
      CuteQSvgFeBlendCall3 call = reinterpret_cast<CuteQSvgFeBlendCall3>(taken[3]);
      bool given = call(this, a0, &a1, &handled);
      if (handled) return given;
    }
    return QSvgFeFilterPrimitive::shouldDrawNode(a0, a1);
  }

  //  QRectF QSvgFeFilterPrimitive::internalFastBounds(QPainter *a0,
  //      QSvgExtraStates &a1) const
  QRectF internalFastBounds(
      QPainter *a0,
      QSvgExtraStates &a1) const override {
    if (taken[4]) {
      int handled = 0;
      CuteQSvgFeBlendCall4 call = reinterpret_cast<CuteQSvgFeBlendCall4>(taken[4]);
      const QRectF * given = call(this, a0, &a1, &handled);
      if (handled && given) return *given;
    }
    return QSvgFeFilterPrimitive::internalFastBounds(a0, a1);
  }

  //  QRectF QSvgFeFilterPrimitive::internalBounds(QPainter *a0,
  //      QSvgExtraStates &a1) const
  QRectF internalBounds(QPainter *a0, QSvgExtraStates &a1) const override {
    if (taken[5]) {
      int handled = 0;
      CuteQSvgFeBlendCall5 call = reinterpret_cast<CuteQSvgFeBlendCall5>(taken[5]);
      const QRectF * given = call(this, a0, &a1, &handled);
      if (handled && given) return *given;
    }
    return QSvgFeFilterPrimitive::internalBounds(a0, a1);
  }

  //  QRectF QSvgStructureNode::decoratedInternalBounds(QPainter *p,
  //      QSvgExtraStates &states) const
  QRectF decoratedInternalBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[6]) {
      int handled = 0;
      CuteQSvgFeBlendCall6 call = reinterpret_cast<CuteQSvgFeBlendCall6>(taken[6]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgStructureNode::decoratedInternalBounds(p, states);
  }

  //  bool QSvgNode::separateFillStroke(const QPainter *a0, const
  //      QSvgExtraStates &a1) const
  bool separateFillStroke(
      const QPainter *a0,
      const QSvgExtraStates &a1) const override {
    if (taken[7]) {
      int handled = 0;
      CuteQSvgFeBlendCall7 call = reinterpret_cast<CuteQSvgFeBlendCall7>(taken[7]);
      bool given = call(this, a0, &a1, &handled);
      if (handled) return given;
    }
    return QSvgNode::separateFillStroke(a0, a1);
  }

  //  QRectF QSvgNode::decoratedBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF decoratedBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[8]) {
      int handled = 0;
      CuteQSvgFeBlendCall8 call = reinterpret_cast<CuteQSvgFeBlendCall8>(taken[8]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgNode::decoratedBounds(p, states);
  }

  //  bool QSvgNode::requiresGroupRendering() const
  bool requiresGroupRendering() const override {
    if (taken[9]) {
      int handled = 0;
      CuteQSvgFeBlendCall9 call = reinterpret_cast<CuteQSvgFeBlendCall9>(taken[9]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QSvgNode::requiresGroupRendering();
  }
};

//  QSvgFeBlend::QSvgFeBlend(QSvgNode *parent, const QString &input, const
//      QString &result, const QSvgRectF &rect, const QString &input2, Mode
//      mode)
extern "C" Q_DECL_EXPORT
QSvgFeBlend *ritual_ZN11QSvgFeBlendC1EP8QSvgNodeRK7QStringS4_RK9QSvgRectFS4_NS_4ModeE(
    QSvgNode *parent,
    const QString *input,
    const QString *result,
    const QSvgRectF *rect,
    const QString *input2,
    QSvgFeBlend::Mode mode) {
  return new CuteQSvgFeBlend(parent, *input, *result, *rect, *input2, mode);
}

//  QSvgFeBlend::~QSvgFeBlend()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSvgFeBlendD1Ev(QSvgFeBlend *self) {
  delete self;
}

//  Type QSvgFeBlend::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_ZNK11QSvgFeBlend4typeEv(const QSvgFeBlend *self) {
  return self->type();
}

//  QImage QSvgFeBlend::apply(const QMap<QString, QImage> &sources, QPainter
//      *p, const QRectF &itemBounds, const QRectF &filterBounds,
//      QtSvg::UnitTypes primitiveUnits, QtSvg::UnitTypes filterUnits) const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK11QSvgFeBlend5applyERK4QMapI7QString6QImageEP8QPainterRK6QRectFSA_N5QtSvg9UnitTypesESC_(
    const QSvgFeBlend *self,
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

//  bool QSvgFeBlend::requiresSourceAlpha() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QSvgFeBlend19requiresSourceAlphaEv(
    const QSvgFeBlend *self) {
  return self->requiresSourceAlpha();
}

//  QString QSvgFeBlend::input2() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QSvgFeBlend6input2Ev(const QSvgFeBlend *self) {
  return new QString(self->input2());
}

//  Mode QSvgFeBlend::mode() const
extern "C" Q_DECL_EXPORT
QSvgFeBlend::Mode ritual_ZNK11QSvgFeBlend4modeEv(const QSvgFeBlend *self) {
  return self->mode();
}

//  a Python function taken by a CuteQSvgFeBlend, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgFeBlend(
    QSvgFeBlend *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSvgFeBlend *>(self)->take(key, call);
}

//  Type QSvgFeBlend::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_own_ZNK11QSvgFeBlend4typeEv(const QSvgFeBlend *self) {
  return self->QSvgFeBlend::type();
}

//  bool QSvgFeBlend::requiresSourceAlpha() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK11QSvgFeBlend19requiresSourceAlphaEv(
    const QSvgFeBlend *self) {
  return self->QSvgFeBlend::requiresSourceAlpha();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString QSvgFeBlend::m_input2
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QSvgFeBlend8m_input2(QSvgFeBlend *self) {
  return new QString(self->m_input2);
}

//  writes the data member QString QSvgFeBlend::m_input2
extern "C" Q_DECL_EXPORT
void ritual_set_11QSvgFeBlend8m_input2(
    QSvgFeBlend *self,
    const QString *value) {
  self->m_input2 = *value;
}

//  reads the data member Mode QSvgFeBlend::m_mode
extern "C" Q_DECL_EXPORT
QSvgFeBlend::Mode ritual_get_11QSvgFeBlend6m_mode(QSvgFeBlend *self) {
  return self->m_mode;
}

//  writes the data member Mode QSvgFeBlend::m_mode
extern "C" Q_DECL_EXPORT
void ritual_set_11QSvgFeBlend6m_mode(
    QSvgFeBlend *self,
    QSvgFeBlend::Mode value) {
  self->m_mode = value;
}
