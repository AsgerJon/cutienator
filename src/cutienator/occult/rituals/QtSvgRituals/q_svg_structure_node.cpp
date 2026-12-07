//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvgstructure_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgstructure_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QSvgStructureNode that Python can take functions over in. Every QSvgStructureNode
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QRectF * (*CuteQSvgStructureNodeCall0)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgStructureNodeCall1)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgStructureNodeCall2)(const void *, const QPainter *, const QSvgExtraStates *, int *);
typedef void (*CuteQSvgStructureNodeCall3)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef int (*CuteQSvgStructureNodeCall4)(const void *, int *);
typedef const QRectF * (*CuteQSvgStructureNodeCall5)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgStructureNodeCall6)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgStructureNodeCall7)(const void *, int *);
typedef bool (*CuteQSvgStructureNodeCall8)(const void *, QPainter *, QSvgExtraStates *, int *);
class CuteQSvgStructureNode : public QSvgStructureNode {
public:
  using QSvgStructureNode::QSvgStructureNode;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK8QSvgNode14internalBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode23decoratedInternalBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode18separateFillStrokeEPK8QPainterRK15QSvgExtraStates")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8QSvgNode11drawCommandEP8QPainterR15QSvgExtraStates")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode4typeEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode18internalFastBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode15decoratedBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode22requiresGroupRenderingEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode14shouldDrawNodeEP8QPainterR15QSvgExtraStates")) {
      taken[8] = call;
      return true;
    }
    return false;
  }

  //  QRectF QSvgStructureNode::internalBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF internalBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[0]) {
      int handled = 0;
      CuteQSvgStructureNodeCall0 call = reinterpret_cast<CuteQSvgStructureNodeCall0>(taken[0]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgStructureNode::internalBounds(p, states);
  }

  //  QRectF QSvgStructureNode::decoratedInternalBounds(QPainter *p,
  //      QSvgExtraStates &states) const
  QRectF decoratedInternalBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[1]) {
      int handled = 0;
      CuteQSvgStructureNodeCall1 call = reinterpret_cast<CuteQSvgStructureNodeCall1>(taken[1]);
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
    if (taken[2]) {
      int handled = 0;
      CuteQSvgStructureNodeCall2 call = reinterpret_cast<CuteQSvgStructureNodeCall2>(taken[2]);
      bool given = call(this, a0, &a1, &handled);
      if (handled) return given;
    }
    return QSvgNode::separateFillStroke(a0, a1);
  }

  //  void QSvgNode::drawCommand(QPainter *p, QSvgExtraStates &states)
  void drawCommand(QPainter *p, QSvgExtraStates &states) override {
    if (taken[3]) {
      int handled = 0;
      CuteQSvgStructureNodeCall3 call = reinterpret_cast<CuteQSvgStructureNodeCall3>(taken[3]);
      call(this, p, &states, &handled);
      if (handled) return;
    }
  }

  //  Type QSvgNode::type() const
  QSvgNode::Type type() const override {
    if (taken[4]) {
      int handled = 0;
      CuteQSvgStructureNodeCall4 call = reinterpret_cast<CuteQSvgStructureNodeCall4>(taken[4]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSvgNode::Type>(given);
    }
    return QSvgNode::Type();
  }

  //  QRectF QSvgNode::internalFastBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF internalFastBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[5]) {
      int handled = 0;
      CuteQSvgStructureNodeCall5 call = reinterpret_cast<CuteQSvgStructureNodeCall5>(taken[5]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgNode::internalFastBounds(p, states);
  }

  //  QRectF QSvgNode::decoratedBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF decoratedBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[6]) {
      int handled = 0;
      CuteQSvgStructureNodeCall6 call = reinterpret_cast<CuteQSvgStructureNodeCall6>(taken[6]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgNode::decoratedBounds(p, states);
  }

  //  bool QSvgNode::requiresGroupRendering() const
  bool requiresGroupRendering() const override {
    if (taken[7]) {
      int handled = 0;
      CuteQSvgStructureNodeCall7 call = reinterpret_cast<CuteQSvgStructureNodeCall7>(taken[7]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QSvgNode::requiresGroupRendering();
  }

  //  bool QSvgNode::shouldDrawNode(QPainter *p, QSvgExtraStates &states)
  //      const
  bool shouldDrawNode(QPainter *p, QSvgExtraStates &states) const override {
    if (taken[8]) {
      int handled = 0;
      CuteQSvgStructureNodeCall8 call = reinterpret_cast<CuteQSvgStructureNodeCall8>(taken[8]);
      bool given = call(this, p, &states, &handled);
      if (handled) return given;
    }
    return QSvgNode::shouldDrawNode(p, states);
  }
};

//  QSvgStructureNode::~QSvgStructureNode()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSvgStructureNodeD1Ev(QSvgStructureNode *self) {
  delete self;
}

//  QRectF QSvgStructureNode::internalBounds(QPainter *p, QSvgExtraStates
//      &states) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK17QSvgStructureNode14internalBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgStructureNode *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->internalBounds(p, *states));
}

//  QRectF QSvgStructureNode::decoratedInternalBounds(QPainter *p,
//      QSvgExtraStates &states) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK17QSvgStructureNode23decoratedInternalBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgStructureNode *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->decoratedInternalBounds(p, *states));
}

//  QSvgNode *QSvgStructureNode::previousSiblingNode(QSvgNode *n) const
extern "C" Q_DECL_EXPORT
QSvgNode *ritual_ZNK17QSvgStructureNode19previousSiblingNodeEP8QSvgNode(
    const QSvgStructureNode *self,
    QSvgNode *n) {
  return self->previousSiblingNode(n);
}

//  const std::list<std::unique_ptr<QSvgNode>>
//      &QSvgStructureNode::renderers() const
extern "C" Q_DECL_EXPORT
const std::list<std::unique_ptr<QSvgNode>> *ritual_ZNK17QSvgStructureNode9renderersB5cxx11Ev(
    const QSvgStructureNode *self) {
  return &(self->renderers());
}

//  void QSvgStructureNode::releaseDescendants()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSvgStructureNode18releaseDescendantsEv(
    QSvgStructureNode *self) {
  self->releaseDescendants();
}

//  a Python function taken by a CuteQSvgStructureNode, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgStructureNode(
    QSvgStructureNode *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSvgStructureNode *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member bool QSvgStructureNode::m_recursing
extern "C" Q_DECL_EXPORT
bool ritual_get_17QSvgStructureNode11m_recursing(QSvgStructureNode *self) {
  return self->m_recursing;
}

//  writes the data member bool QSvgStructureNode::m_recursing
extern "C" Q_DECL_EXPORT
void ritual_set_17QSvgStructureNode11m_recursing(
    QSvgStructureNode *self,
    bool value) {
  self->m_recursing = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSvgStructureNode::QSvgStructureNode(QSvgNode *parent)
extern "C" Q_DECL_EXPORT
QSvgStructureNode *ritual_ZN17QSvgStructureNodeC1EP8QSvgNode(
    QSvgNode *parent) {
  return new CuteQSvgStructureNode(parent);
}

//  QRectF QSvgStructureNode::internalBounds(QPainter *p, QSvgExtraStates
//      &states) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK17QSvgStructureNode14internalBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgStructureNode *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->QSvgStructureNode::internalBounds(p, *states));
}

//  QRectF QSvgStructureNode::decoratedInternalBounds(QPainter *p,
//      QSvgExtraStates &states) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK17QSvgStructureNode23decoratedInternalBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgStructureNode *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(
      self->QSvgStructureNode::decoratedInternalBounds(
          p,
          *states));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtSvg/private/qsvgnode_p.h>
#include <QtCore/qstring.h>

//  void QSvgStructureNode::addChild(QSvgDocument *doc,
//      std::unique_ptr<QSvgNode> child, const QString &id)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSvgStructureNode8addChildEP12QSvgDocumentSt10unique_ptrI8QSvgNodeSt14default_deleteIS3_EERK7QString(
    QSvgStructureNode *self,
    QSvgDocument *doc,
    QSvgNode *child,
    const QString *id) {
  self->addChild(doc, std::unique_ptr<QSvgNode>(child), *id);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgStructureNode, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgStructureNode() {
  return new QMetaType(QMetaType::fromType<QSvgStructureNode>());
}
