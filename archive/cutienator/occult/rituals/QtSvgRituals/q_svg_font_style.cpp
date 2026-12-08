//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvgstyle_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qfont.h>
#include <cstring>

//  A QSvgFontStyle that Python can take functions over in. Every QSvgFontStyle
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQSvgFontStyleCall0)(const void *, QPainter *, const QSvgNode *, QSvgExtraStates *, int *);
typedef void (*CuteQSvgFontStyleCall1)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef int (*CuteQSvgFontStyleCall2)(const void *, int *);
typedef bool (*CuteQSvgFontStyleCall3)(const void *, int *);
class CuteQSvgFontStyle : public QSvgFontStyle {
public:
  using QSvgFontStyle::QSvgFontStyle;
  CuteQSvgFontStyle(const QSvgFontStyle & other) : QSvgFontStyle(other) {}
  void *taken[4] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN17QSvgStyleProperty5applyEP8QPainterPK8QSvgNodeR15QSvgExtraStates")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QSvgStyleProperty6revertEP8QPainterR15QSvgExtraStates")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QSvgStyleProperty4typeEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QSvgStyleProperty9isDefaultEv")) {
      taken[3] = call;
      return true;
    }
    return false;
  }

  //  void QSvgFontStyle::apply(QPainter *p, const QSvgNode *node,
  //      QSvgExtraStates &states)
  void apply(
      QPainter *p,
      const QSvgNode *node,
      QSvgExtraStates &states) override {
    if (taken[0]) {
      int handled = 0;
      CuteQSvgFontStyleCall0 call = reinterpret_cast<CuteQSvgFontStyleCall0>(taken[0]);
      call(this, p, node, &states, &handled);
      if (handled) return;
    }
    QSvgFontStyle::apply(p, node, states);
  }

  //  void QSvgFontStyle::revert(QPainter *p, QSvgExtraStates &states)
  void revert(QPainter *p, QSvgExtraStates &states) override {
    if (taken[1]) {
      int handled = 0;
      CuteQSvgFontStyleCall1 call = reinterpret_cast<CuteQSvgFontStyleCall1>(taken[1]);
      call(this, p, &states, &handled);
      if (handled) return;
    }
    QSvgFontStyle::revert(p, states);
  }

  //  Type QSvgFontStyle::type() const
  QSvgStyleProperty::Type type() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQSvgFontStyleCall2 call = reinterpret_cast<CuteQSvgFontStyleCall2>(taken[2]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSvgStyleProperty::Type>(given);
    }
    return QSvgFontStyle::type();
  }

  //  bool QSvgStyleProperty::isDefault() const
  bool isDefault() const override {
    if (taken[3]) {
      int handled = 0;
      CuteQSvgFontStyleCall3 call = reinterpret_cast<CuteQSvgFontStyleCall3>(taken[3]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QSvgStyleProperty::isDefault();
  }
};

//  QSvgFontStyle::QSvgFontStyle()
extern "C" Q_DECL_EXPORT
QSvgFontStyle *ritual_ZN13QSvgFontStyleC1Ev() {
  return new CuteQSvgFontStyle();
}

//  QSvgFontStyle::~QSvgFontStyle()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSvgFontStyleD1Ev(QSvgFontStyle *self) {
  delete self;
}

//  void QSvgFontStyle::apply(QPainter *p, const QSvgNode *node,
//      QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSvgFontStyle5applyEP8QPainterPK8QSvgNodeR15QSvgExtraStates(
    QSvgFontStyle *self,
    QPainter *p,
    const QSvgNode *node,
    QSvgExtraStates *states) {
  self->apply(p, node, *states);
}

//  void QSvgFontStyle::revert(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSvgFontStyle6revertEP8QPainterR15QSvgExtraStates(
    QSvgFontStyle *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->revert(p, *states);
}

//  Type QSvgFontStyle::type() const
extern "C" Q_DECL_EXPORT
QSvgStyleProperty::Type ritual_ZNK13QSvgFontStyle4typeEv(
    const QSvgFontStyle *self) {
  return self->type();
}

//  void QSvgFontStyle::setSize(qreal size)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSvgFontStyle7setSizeEd(QSvgFontStyle *self, qreal size) {
  self->setSize(size);
}

//  void QSvgFontStyle::setTextAnchor(Qt::Alignment anchor)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSvgFontStyle13setTextAnchorE6QFlagsIN2Qt13AlignmentFlagEE(
    QSvgFontStyle *self,
    int anchor) {
  self->setTextAnchor(QFlags<Qt::AlignmentFlag>::fromInt(anchor));
}

//  void QSvgFontStyle::setFamily(const QString &family)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSvgFontStyle9setFamilyERK7QString(
    QSvgFontStyle *self,
    const QString *family) {
  self->setFamily(*family);
}

//  void QSvgFontStyle::setStyle(QFont::Style fontStyle)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSvgFontStyle8setStyleEN5QFont5StyleE(
    QSvgFontStyle *self,
    QFont::Style fontStyle) {
  self->setStyle(fontStyle);
}

//  void QSvgFontStyle::setVariant(QFont::Capitalization fontVariant)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSvgFontStyle10setVariantEN5QFont14CapitalizationE(
    QSvgFontStyle *self,
    QFont::Capitalization fontVariant) {
  self->setVariant(fontVariant);
}

//  void QSvgFontStyle::setWeight(int weight)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSvgFontStyle9setWeightEi(QSvgFontStyle *self, int weight) {
  self->setWeight(weight);
}

//  const QFont &QSvgFontStyle::qfont() const
extern "C" Q_DECL_EXPORT
QFont *ritual_ZNK13QSvgFontStyle5qfontEv(const QSvgFontStyle *self) {
  return new QFont(self->qfont());
}

//  a Python function taken by a CuteQSvgFontStyle, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgFontStyle(
    QSvgFontStyle *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSvgFontStyle *>(self)->take(key, call);
}

//  Type QSvgFontStyle::type() const
extern "C" Q_DECL_EXPORT
QSvgStyleProperty::Type ritual_own_ZNK13QSvgFontStyle4typeEv(
    const QSvgFontStyle *self) {
  return self->QSvgFontStyle::type();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSvgFontStyle::QSvgFontStyle(const QSvgFontStyle &other)
extern "C" Q_DECL_EXPORT
QSvgFontStyle *ritual_ZN13QSvgFontStyleC1ERKS_(const QSvgFontStyle *other) {
  return new CuteQSvgFontStyle(*other);
}

//  reads the data member QFont QSvgFontStyle::m_qfont
extern "C" Q_DECL_EXPORT
QFont *ritual_get_13QSvgFontStyle7m_qfont(QSvgFontStyle *self) {
  return &self->m_qfont;
}

//  writes the data member QFont QSvgFontStyle::m_qfont
extern "C" Q_DECL_EXPORT
void ritual_set_13QSvgFontStyle7m_qfont(
    QSvgFontStyle *self,
    const QFont *value) {
  self->m_qfont = *value;
}

//  reads the data member int QSvgFontStyle::m_weight
extern "C" Q_DECL_EXPORT
int ritual_get_13QSvgFontStyle8m_weight(QSvgFontStyle *self) {
  return self->m_weight;
}

//  writes the data member int QSvgFontStyle::m_weight
extern "C" Q_DECL_EXPORT
void ritual_set_13QSvgFontStyle8m_weight(QSvgFontStyle *self, int value) {
  self->m_weight = value;
}

//  reads the data member Qt::Alignment QSvgFontStyle::m_textAnchor
extern "C" Q_DECL_EXPORT
int ritual_get_13QSvgFontStyle12m_textAnchor(QSvgFontStyle *self) {
  return static_cast<int>(self->m_textAnchor.toInt());
}

//  writes the data member Qt::Alignment QSvgFontStyle::m_textAnchor
extern "C" Q_DECL_EXPORT
void ritual_set_13QSvgFontStyle12m_textAnchor(
    QSvgFontStyle *self,
    int value) {
  self->m_textAnchor = QFlags<Qt::AlignmentFlag>::fromInt(value);
}

//  reads the data member QSvgFont * QSvgFontStyle::m_oldSvgFont
extern "C" Q_DECL_EXPORT
QSvgFont *ritual_get_13QSvgFontStyle12m_oldSvgFont(QSvgFontStyle *self) {
  return self->m_oldSvgFont;
}

//  writes the data member QSvgFont * QSvgFontStyle::m_oldSvgFont
extern "C" Q_DECL_EXPORT
void ritual_set_13QSvgFontStyle12m_oldSvgFont(
    QSvgFontStyle *self,
    QSvgFont *value) {
  self->m_oldSvgFont = value;
}

//  reads the data member QFont QSvgFontStyle::m_oldQFont
extern "C" Q_DECL_EXPORT
QFont *ritual_get_13QSvgFontStyle10m_oldQFont(QSvgFontStyle *self) {
  return &self->m_oldQFont;
}

//  writes the data member QFont QSvgFontStyle::m_oldQFont
extern "C" Q_DECL_EXPORT
void ritual_set_13QSvgFontStyle10m_oldQFont(
    QSvgFontStyle *self,
    const QFont *value) {
  self->m_oldQFont = *value;
}

//  reads the data member Qt::Alignment QSvgFontStyle::m_oldTextAnchor
extern "C" Q_DECL_EXPORT
int ritual_get_13QSvgFontStyle15m_oldTextAnchor(QSvgFontStyle *self) {
  return static_cast<int>(self->m_oldTextAnchor.toInt());
}

//  writes the data member Qt::Alignment QSvgFontStyle::m_oldTextAnchor
extern "C" Q_DECL_EXPORT
void ritual_set_13QSvgFontStyle15m_oldTextAnchor(
    QSvgFontStyle *self,
    int value) {
  self->m_oldTextAnchor = QFlags<Qt::AlignmentFlag>::fromInt(value);
}

//  reads the data member int QSvgFontStyle::m_oldWeight
extern "C" Q_DECL_EXPORT
int ritual_get_13QSvgFontStyle11m_oldWeight(QSvgFontStyle *self) {
  return self->m_oldWeight;
}

//  writes the data member int QSvgFontStyle::m_oldWeight
extern "C" Q_DECL_EXPORT
void ritual_set_13QSvgFontStyle11m_oldWeight(
    QSvgFontStyle *self,
    int value) {
  self->m_oldWeight = value;
}

//  reads the data member uint QSvgFontStyle::m_familySet
extern "C" Q_DECL_EXPORT
uint ritual_get_13QSvgFontStyle11m_familySet(QSvgFontStyle *self) {
  return self->m_familySet;
}

//  writes the data member uint QSvgFontStyle::m_familySet
extern "C" Q_DECL_EXPORT
void ritual_set_13QSvgFontStyle11m_familySet(
    QSvgFontStyle *self,
    uint value) {
  self->m_familySet = value;
}

//  reads the data member uint QSvgFontStyle::m_sizeSet
extern "C" Q_DECL_EXPORT
uint ritual_get_13QSvgFontStyle9m_sizeSet(QSvgFontStyle *self) {
  return self->m_sizeSet;
}

//  writes the data member uint QSvgFontStyle::m_sizeSet
extern "C" Q_DECL_EXPORT
void ritual_set_13QSvgFontStyle9m_sizeSet(QSvgFontStyle *self, uint value) {
  self->m_sizeSet = value;
}

//  reads the data member uint QSvgFontStyle::m_styleSet
extern "C" Q_DECL_EXPORT
uint ritual_get_13QSvgFontStyle10m_styleSet(QSvgFontStyle *self) {
  return self->m_styleSet;
}

//  writes the data member uint QSvgFontStyle::m_styleSet
extern "C" Q_DECL_EXPORT
void ritual_set_13QSvgFontStyle10m_styleSet(
    QSvgFontStyle *self,
    uint value) {
  self->m_styleSet = value;
}

//  reads the data member uint QSvgFontStyle::m_variantSet
extern "C" Q_DECL_EXPORT
uint ritual_get_13QSvgFontStyle12m_variantSet(QSvgFontStyle *self) {
  return self->m_variantSet;
}

//  writes the data member uint QSvgFontStyle::m_variantSet
extern "C" Q_DECL_EXPORT
void ritual_set_13QSvgFontStyle12m_variantSet(
    QSvgFontStyle *self,
    uint value) {
  self->m_variantSet = value;
}

//  reads the data member uint QSvgFontStyle::m_weightSet
extern "C" Q_DECL_EXPORT
uint ritual_get_13QSvgFontStyle11m_weightSet(QSvgFontStyle *self) {
  return self->m_weightSet;
}

//  writes the data member uint QSvgFontStyle::m_weightSet
extern "C" Q_DECL_EXPORT
void ritual_set_13QSvgFontStyle11m_weightSet(
    QSvgFontStyle *self,
    uint value) {
  self->m_weightSet = value;
}

//  reads the data member uint QSvgFontStyle::m_textAnchorSet
extern "C" Q_DECL_EXPORT
uint ritual_get_13QSvgFontStyle15m_textAnchorSet(QSvgFontStyle *self) {
  return self->m_textAnchorSet;
}

//  writes the data member uint QSvgFontStyle::m_textAnchorSet
extern "C" Q_DECL_EXPORT
void ritual_set_13QSvgFontStyle15m_textAnchorSet(
    QSvgFontStyle *self,
    uint value) {
  self->m_textAnchorSet = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QSvgFontStyle::apply(QPainter *p, const QSvgNode *node,
//      QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QSvgFontStyle5applyEP8QPainterPK8QSvgNodeR15QSvgExtraStates(
    QSvgFontStyle *self,
    QPainter *p,
    const QSvgNode *node,
    QSvgExtraStates *states) {
  self->QSvgFontStyle::apply(p, node, *states);
}

//  void QSvgFontStyle::revert(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QSvgFontStyle6revertEP8QPainterR15QSvgExtraStates(
    QSvgFontStyle *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->QSvgFontStyle::revert(p, *states);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgFontStyle, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgFontStyle() {
  return new QMetaType(QMetaType::fromType<QSvgFontStyle>());
}
