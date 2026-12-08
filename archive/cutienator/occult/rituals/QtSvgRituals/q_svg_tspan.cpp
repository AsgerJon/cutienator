//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvggraphics_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvggraphics_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstringview.h>
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>
#include <cstring>

//  A QSvgTspan that Python can take functions over in. Every QSvgTspan
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQSvgTspanCall0)(const void *, int *);
typedef void (*CuteQSvgTspanCall1)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgTspanCall2)(const void *, const QPainter *, const QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgTspanCall3)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgTspanCall4)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgTspanCall5)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgTspanCall6)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgTspanCall7)(const void *, int *);
typedef bool (*CuteQSvgTspanCall8)(const void *, QPainter *, QSvgExtraStates *, int *);
class CuteQSvgTspan : public QSvgTspan {
public:
  using QSvgTspan::QSvgTspan;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK8QSvgNode4typeEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8QSvgNode11drawCommandEP8QPainterR15QSvgExtraStates")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode18separateFillStrokeEPK8QPainterRK15QSvgExtraStates")) {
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

  //  Type QSvgTspan::type() const
  QSvgNode::Type type() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQSvgTspanCall0 call = reinterpret_cast<CuteQSvgTspanCall0>(taken[0]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSvgNode::Type>(given);
    }
    return QSvgTspan::type();
  }

  //  void QSvgTspan::drawCommand(QPainter *a0, QSvgExtraStates &a1)
  void drawCommand(QPainter *a0, QSvgExtraStates &a1) override {
    if (taken[1]) {
      int handled = 0;
      CuteQSvgTspanCall1 call = reinterpret_cast<CuteQSvgTspanCall1>(taken[1]);
      call(this, a0, &a1, &handled);
      if (handled) return;
    }
    QSvgTspan::drawCommand(a0, a1);
  }

  //  bool QSvgNode::separateFillStroke(const QPainter *a0, const
  //      QSvgExtraStates &a1) const
  bool separateFillStroke(
      const QPainter *a0,
      const QSvgExtraStates &a1) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQSvgTspanCall2 call = reinterpret_cast<CuteQSvgTspanCall2>(taken[2]);
      bool given = call(this, a0, &a1, &handled);
      if (handled) return given;
    }
    return QSvgNode::separateFillStroke(a0, a1);
  }

  //  QRectF QSvgNode::internalFastBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF internalFastBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[3]) {
      int handled = 0;
      CuteQSvgTspanCall3 call = reinterpret_cast<CuteQSvgTspanCall3>(taken[3]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgNode::internalFastBounds(p, states);
  }

  //  QRectF QSvgNode::internalBounds(QPainter *p, QSvgExtraStates &states)
  //      const
  QRectF internalBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[4]) {
      int handled = 0;
      CuteQSvgTspanCall4 call = reinterpret_cast<CuteQSvgTspanCall4>(taken[4]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgNode::internalBounds(p, states);
  }

  //  QRectF QSvgNode::decoratedInternalBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF decoratedInternalBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[5]) {
      int handled = 0;
      CuteQSvgTspanCall5 call = reinterpret_cast<CuteQSvgTspanCall5>(taken[5]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgNode::decoratedInternalBounds(p, states);
  }

  //  QRectF QSvgNode::decoratedBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF decoratedBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[6]) {
      int handled = 0;
      CuteQSvgTspanCall6 call = reinterpret_cast<CuteQSvgTspanCall6>(taken[6]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgNode::decoratedBounds(p, states);
  }

  //  bool QSvgNode::requiresGroupRendering() const
  bool requiresGroupRendering() const override {
    if (taken[7]) {
      int handled = 0;
      CuteQSvgTspanCall7 call = reinterpret_cast<CuteQSvgTspanCall7>(taken[7]);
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
      CuteQSvgTspanCall8 call = reinterpret_cast<CuteQSvgTspanCall8>(taken[8]);
      bool given = call(this, p, &states, &handled);
      if (handled) return given;
    }
    return QSvgNode::shouldDrawNode(p, states);
  }
};

//  QSvgTspan::QSvgTspan(QSvgNode *parent, bool isProperTspan)
extern "C" Q_DECL_EXPORT
QSvgTspan *ritual_ZN9QSvgTspanC1EP8QSvgNodeb(
    QSvgNode *parent,
    bool isProperTspan) {
  return new CuteQSvgTspan(parent, isProperTspan);
}

//  QSvgTspan::~QSvgTspan()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QSvgTspanD1Ev(QSvgTspan *self) {
  delete self;
}

//  Type QSvgTspan::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_ZNK9QSvgTspan4typeEv(const QSvgTspan *self) {
  return self->type();
}

//  void QSvgTspan::drawCommand(QPainter *a0, QSvgExtraStates &a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QSvgTspan11drawCommandEP8QPainterR15QSvgExtraStates(
    QSvgTspan *self,
    QPainter *a0,
    QSvgExtraStates *a1) {
  self->drawCommand(a0, *a1);
}

//  void QSvgTspan::addText(QStringView text)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QSvgTspan7addTextE11QStringView(
    QSvgTspan *self,
    const QString *text) {
  self->addText(QStringView(*text));
}

//  const QString &QSvgTspan::text() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK9QSvgTspan4textEv(const QSvgTspan *self) {
  return new QString(self->text());
}

//  bool QSvgTspan::isTspan() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QSvgTspan7isTspanEv(const QSvgTspan *self) {
  return self->isTspan();
}

//  void QSvgTspan::setWhitespaceMode(QSvgText::WhitespaceMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QSvgTspan17setWhitespaceModeEN8QSvgText14WhitespaceModeE(
    QSvgTspan *self,
    QSvgText::WhitespaceMode mode) {
  self->setWhitespaceMode(mode);
}

//  QSvgText::WhitespaceMode QSvgTspan::whitespaceMode() const
extern "C" Q_DECL_EXPORT
QSvgText::WhitespaceMode ritual_ZNK9QSvgTspan14whitespaceModeEv(
    const QSvgTspan *self) {
  return self->whitespaceMode();
}

//  a Python function taken by a CuteQSvgTspan, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgTspan(QSvgTspan *self, const char *key, void *call) {
  return static_cast<CuteQSvgTspan *>(self)->take(key, call);
}

//  Type QSvgTspan::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_own_ZNK9QSvgTspan4typeEv(const QSvgTspan *self) {
  return self->QSvgTspan::type();
}

//  QList<QSvgTspan *>::QList()
extern "C" Q_DECL_EXPORT
QList<QSvgTspan *> *ritual_list_make_QSvgTspan_ptr() {
  return new QList<QSvgTspan *>();
}

//  void QList<QSvgTspan *>::append(const QSvgTspan * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSvgTspan_ptr(
    QList<QSvgTspan *> *self,
    QSvgTspan *element) {
  self->append(element);
}

//  qsizetype QList<QSvgTspan *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSvgTspan_ptr(const QList<QSvgTspan *> *self) {
  return self->size();
}

//  const QSvgTspan * &QList<QSvgTspan *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QSvgTspan *ritual_list_at_QSvgTspan_ptr(
    const QList<QSvgTspan *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QSvgTspan *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSvgTspan_ptr(QList<QSvgTspan *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString QSvgTspan::m_text
extern "C" Q_DECL_EXPORT
QString *ritual_get_9QSvgTspan6m_text(QSvgTspan *self) {
  return new QString(self->m_text);
}

//  writes the data member QString QSvgTspan::m_text
extern "C" Q_DECL_EXPORT
void ritual_set_9QSvgTspan6m_text(QSvgTspan *self, const QString *value) {
  self->m_text = *value;
}

//  reads the data member QSvgText::WhitespaceMode QSvgTspan::m_mode
extern "C" Q_DECL_EXPORT
QSvgText::WhitespaceMode ritual_get_9QSvgTspan6m_mode(QSvgTspan *self) {
  return self->m_mode;
}

//  writes the data member QSvgText::WhitespaceMode QSvgTspan::m_mode
extern "C" Q_DECL_EXPORT
void ritual_set_9QSvgTspan6m_mode(
    QSvgTspan *self,
    QSvgText::WhitespaceMode value) {
  self->m_mode = value;
}

//  reads the data member bool QSvgTspan::m_isTspan
extern "C" Q_DECL_EXPORT
bool ritual_get_9QSvgTspan9m_isTspan(QSvgTspan *self) {
  return self->m_isTspan;
}

//  writes the data member bool QSvgTspan::m_isTspan
extern "C" Q_DECL_EXPORT
void ritual_set_9QSvgTspan9m_isTspan(QSvgTspan *self, bool value) {
  self->m_isTspan = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QSvgTspan::drawCommand(QPainter *a0, QSvgExtraStates &a1)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QSvgTspan11drawCommandEP8QPainterR15QSvgExtraStates(
    QSvgTspan *self,
    QPainter *a0,
    QSvgExtraStates *a1) {
  self->QSvgTspan::drawCommand(a0, *a1);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgTspan, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgTspan() {
  return new QMetaType(QMetaType::fromType<QSvgTspan>());
}

//  the QMetaType of QList<QSvgTspan *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSvgTspan_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QSvgTspan *>>());
}

//  the QMetaSequence of QList<QSvgTspan *>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSvgTspan_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSvgTspan *>>());
}
