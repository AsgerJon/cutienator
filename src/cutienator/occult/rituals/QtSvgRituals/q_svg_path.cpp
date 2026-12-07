//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvggraphics_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvggraphics_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpainterpath.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#include <cstring>

//  A QSvgPath that Python can take functions over in. Every QSvgPath
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQSvgPathCall0)(const void *, const QPainter *, const QSvgExtraStates *, int *);
typedef void (*CuteQSvgPathCall1)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef int (*CuteQSvgPathCall2)(const void *, int *);
typedef const QRectF * (*CuteQSvgPathCall3)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgPathCall4)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgPathCall5)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgPathCall6)(const void *, int *);
typedef const QRectF * (*CuteQSvgPathCall7)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgPathCall8)(const void *, QPainter *, QSvgExtraStates *, int *);
class CuteQSvgPath : public QSvgPath {
public:
  using QSvgPath::QSvgPath;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK8QSvgNode18separateFillStrokeEPK8QPainterRK15QSvgExtraStates")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8QSvgNode11drawCommandEP8QPainterR15QSvgExtraStates")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode4typeEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode18internalFastBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode14internalBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode23decoratedInternalBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode22requiresGroupRenderingEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode15decoratedBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode14shouldDrawNodeEP8QPainterR15QSvgExtraStates")) {
      taken[8] = call;
      return true;
    }
    return false;
  }

  //  bool QSvgPath::separateFillStroke(const QPainter *a0, const
  //      QSvgExtraStates &a1) const
  bool separateFillStroke(
      const QPainter *a0,
      const QSvgExtraStates &a1) const override {
    if (taken[0]) {
      int handled = 0;
      CuteQSvgPathCall0 call = reinterpret_cast<CuteQSvgPathCall0>(taken[0]);
      bool given = call(this, a0, &a1, &handled);
      if (handled) return given;
    }
    return QSvgPath::separateFillStroke(a0, a1);
  }

  //  void QSvgPath::drawCommand(QPainter *p, QSvgExtraStates &states)
  void drawCommand(QPainter *p, QSvgExtraStates &states) override {
    if (taken[1]) {
      int handled = 0;
      CuteQSvgPathCall1 call = reinterpret_cast<CuteQSvgPathCall1>(taken[1]);
      call(this, p, &states, &handled);
      if (handled) return;
    }
    QSvgPath::drawCommand(p, states);
  }

  //  Type QSvgPath::type() const
  QSvgNode::Type type() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQSvgPathCall2 call = reinterpret_cast<CuteQSvgPathCall2>(taken[2]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSvgNode::Type>(given);
    }
    return QSvgPath::type();
  }

  //  QRectF QSvgPath::internalFastBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF internalFastBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[3]) {
      int handled = 0;
      CuteQSvgPathCall3 call = reinterpret_cast<CuteQSvgPathCall3>(taken[3]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgPath::internalFastBounds(p, states);
  }

  //  QRectF QSvgPath::internalBounds(QPainter *p, QSvgExtraStates &states)
  //      const
  QRectF internalBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[4]) {
      int handled = 0;
      CuteQSvgPathCall4 call = reinterpret_cast<CuteQSvgPathCall4>(taken[4]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgPath::internalBounds(p, states);
  }

  //  QRectF QSvgPath::decoratedInternalBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF decoratedInternalBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[5]) {
      int handled = 0;
      CuteQSvgPathCall5 call = reinterpret_cast<CuteQSvgPathCall5>(taken[5]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgPath::decoratedInternalBounds(p, states);
  }

  //  bool QSvgPath::requiresGroupRendering() const
  bool requiresGroupRendering() const override {
    if (taken[6]) {
      int handled = 0;
      CuteQSvgPathCall6 call = reinterpret_cast<CuteQSvgPathCall6>(taken[6]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QSvgPath::requiresGroupRendering();
  }

  //  QRectF QSvgNode::decoratedBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF decoratedBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[7]) {
      int handled = 0;
      CuteQSvgPathCall7 call = reinterpret_cast<CuteQSvgPathCall7>(taken[7]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgNode::decoratedBounds(p, states);
  }

  //  bool QSvgNode::shouldDrawNode(QPainter *p, QSvgExtraStates &states)
  //      const
  bool shouldDrawNode(QPainter *p, QSvgExtraStates &states) const override {
    if (taken[8]) {
      int handled = 0;
      CuteQSvgPathCall8 call = reinterpret_cast<CuteQSvgPathCall8>(taken[8]);
      bool given = call(this, p, &states, &handled);
      if (handled) return given;
    }
    return QSvgNode::shouldDrawNode(p, states);
  }
};

//  QSvgPath::QSvgPath(QSvgNode *parent, const QPainterPath &qpath)
extern "C" Q_DECL_EXPORT
QSvgPath *ritual_ZN8QSvgPathC1EP8QSvgNodeRK12QPainterPath(
    QSvgNode *parent,
    const QPainterPath *qpath) {
  return new CuteQSvgPath(parent, *qpath);
}

//  QSvgPath::~QSvgPath()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSvgPathD1Ev(QSvgPath *self) {
  delete self;
}

//  bool QSvgPath::separateFillStroke(const QPainter *a0, const
//      QSvgExtraStates &a1) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QSvgPath18separateFillStrokeEPK8QPainterRK15QSvgExtraStates(
    const QSvgPath *self,
    const QPainter *a0,
    const QSvgExtraStates *a1) {
  return self->separateFillStroke(a0, *a1);
}

//  void QSvgPath::drawCommand(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSvgPath11drawCommandEP8QPainterR15QSvgExtraStates(
    QSvgPath *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->drawCommand(p, *states);
}

//  Type QSvgPath::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_ZNK8QSvgPath4typeEv(const QSvgPath *self) {
  return self->type();
}

//  QRectF QSvgPath::internalFastBounds(QPainter *p, QSvgExtraStates &states)
//      const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK8QSvgPath18internalFastBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgPath *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->internalFastBounds(p, *states));
}

//  QRectF QSvgPath::internalBounds(QPainter *p, QSvgExtraStates &states)
//      const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK8QSvgPath14internalBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgPath *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->internalBounds(p, *states));
}

//  QRectF QSvgPath::decoratedInternalBounds(QPainter *p, QSvgExtraStates
//      &states) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK8QSvgPath23decoratedInternalBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgPath *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->decoratedInternalBounds(p, *states));
}

//  bool QSvgPath::requiresGroupRendering() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QSvgPath22requiresGroupRenderingEv(const QSvgPath *self) {
  return self->requiresGroupRendering();
}

//  const QPainterPath &QSvgPath::path() const
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_ZNK8QSvgPath4pathEv(const QSvgPath *self) {
  return new QPainterPath(self->path());
}

//  a Python function taken by a CuteQSvgPath, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgPath(QSvgPath *self, const char *key, void *call) {
  return static_cast<CuteQSvgPath *>(self)->take(key, call);
}

//  bool QSvgPath::separateFillStroke(const QPainter *a0, const
//      QSvgExtraStates &a1) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK8QSvgPath18separateFillStrokeEPK8QPainterRK15QSvgExtraStates(
    const QSvgPath *self,
    const QPainter *a0,
    const QSvgExtraStates *a1) {
  return self->QSvgPath::separateFillStroke(a0, *a1);
}

//  Type QSvgPath::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_own_ZNK8QSvgPath4typeEv(const QSvgPath *self) {
  return self->QSvgPath::type();
}

//  bool QSvgPath::requiresGroupRendering() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK8QSvgPath22requiresGroupRenderingEv(
    const QSvgPath *self) {
  return self->QSvgPath::requiresGroupRendering();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QPainterPath QSvgPath::m_path
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_get_8QSvgPath6m_path(QSvgPath *self) {
  return &self->m_path;
}

//  writes the data member QPainterPath QSvgPath::m_path
extern "C" Q_DECL_EXPORT
void ritual_set_8QSvgPath6m_path(QSvgPath *self, const QPainterPath *value) {
  self->m_path = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QSvgPath::drawCommand(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QSvgPath11drawCommandEP8QPainterR15QSvgExtraStates(
    QSvgPath *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->QSvgPath::drawCommand(p, *states);
}

//  QRectF QSvgPath::internalFastBounds(QPainter *p, QSvgExtraStates &states)
//      const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK8QSvgPath18internalFastBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgPath *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->QSvgPath::internalFastBounds(p, *states));
}

//  QRectF QSvgPath::internalBounds(QPainter *p, QSvgExtraStates &states)
//      const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK8QSvgPath14internalBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgPath *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->QSvgPath::internalBounds(p, *states));
}

//  QRectF QSvgPath::decoratedInternalBounds(QPainter *p, QSvgExtraStates
//      &states) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK8QSvgPath23decoratedInternalBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgPath *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->QSvgPath::decoratedInternalBounds(p, *states));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgPath, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgPath() {
  return new QMetaType(QMetaType::fromType<QSvgPath>());
}
