//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qcssparser_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(cssparser)
#if !defined(QT_NO_CSSPARSER)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qcssparser_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtCore/QList>

//  A QCss::StyleSelector that Python can take functions over in. Every QCss::StyleSelector
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_CSSPARSER)
typedef bool (*CuteQCss_StyleSelectorCall0)(const void *, const QCss::StyleSelector::NodePtr *, const QString *, int *);
#endif  // !defined(QT_NO_CSSPARSER)
#if !defined(QT_NO_CSSPARSER)
typedef QString * (*CuteQCss_StyleSelectorCall1)(const void *, const QCss::StyleSelector::NodePtr *, const QCss::AttributeSelector *, int *);
#endif  // !defined(QT_NO_CSSPARSER)
#if !defined(QT_NO_CSSPARSER)
typedef bool (*CuteQCss_StyleSelectorCall2)(const void *, const QCss::StyleSelector::NodePtr *, int *);
#endif  // !defined(QT_NO_CSSPARSER)
#if !defined(QT_NO_CSSPARSER)
typedef const QList<QString> * (*CuteQCss_StyleSelectorCall3)(const void *, const QCss::StyleSelector::NodePtr *, int *);
#endif  // !defined(QT_NO_CSSPARSER)
#if !defined(QT_NO_CSSPARSER)
typedef const QList<QString> * (*CuteQCss_StyleSelectorCall4)(const void *, const QCss::StyleSelector::NodePtr *, int *);
#endif  // !defined(QT_NO_CSSPARSER)
#if !defined(QT_NO_CSSPARSER)
typedef bool (*CuteQCss_StyleSelectorCall5)(const void *, const QCss::StyleSelector::NodePtr *, int *);
#endif  // !defined(QT_NO_CSSPARSER)
#if !defined(QT_NO_CSSPARSER)
typedef const QCss::StyleSelector::NodePtr * (*CuteQCss_StyleSelectorCall6)(const void *, const QCss::StyleSelector::NodePtr *, int *);
#endif  // !defined(QT_NO_CSSPARSER)
#if !defined(QT_NO_CSSPARSER)
typedef const QCss::StyleSelector::NodePtr * (*CuteQCss_StyleSelectorCall7)(const void *, const QCss::StyleSelector::NodePtr *, int *);
#endif  // !defined(QT_NO_CSSPARSER)
#if !defined(QT_NO_CSSPARSER)
typedef const QCss::StyleSelector::NodePtr * (*CuteQCss_StyleSelectorCall8)(const void *, const QCss::StyleSelector::NodePtr *, int *);
#endif  // !defined(QT_NO_CSSPARSER)
#if !defined(QT_NO_CSSPARSER)
typedef void (*CuteQCss_StyleSelectorCall9)(const void *, const QCss::StyleSelector::NodePtr *, int *);
#endif  // !defined(QT_NO_CSSPARSER)
class CuteQCss_StyleSelector : public QCss::StyleSelector {
public:
  using QCss::StyleSelector::StyleSelector;
  void *taken[10] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_CSSPARSER)
    if (!std::strcmp(key, "_ZNK4QCss13StyleSelector14nodeNameEqualsENS0_7NodePtrERK7QString")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_CSSPARSER)
#if !defined(QT_NO_CSSPARSER)
    if (!std::strcmp(key, "_ZNK4QCss13StyleSelector14attributeValueENS0_7NodePtrERKNS_17AttributeSelectorE")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_CSSPARSER)
#if !defined(QT_NO_CSSPARSER)
    if (!std::strcmp(key, "_ZNK4QCss13StyleSelector13hasAttributesENS0_7NodePtrE")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_CSSPARSER)
#if !defined(QT_NO_CSSPARSER)
    if (!std::strcmp(key, "_ZNK4QCss13StyleSelector7nodeIdsENS0_7NodePtrE")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_CSSPARSER)
#if !defined(QT_NO_CSSPARSER)
    if (!std::strcmp(key, "_ZNK4QCss13StyleSelector9nodeNamesENS0_7NodePtrE")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_CSSPARSER)
#if !defined(QT_NO_CSSPARSER)
    if (!std::strcmp(key, "_ZNK4QCss13StyleSelector10isNullNodeENS0_7NodePtrE")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_CSSPARSER)
#if !defined(QT_NO_CSSPARSER)
    if (!std::strcmp(key, "_ZNK4QCss13StyleSelector10parentNodeENS0_7NodePtrE")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_CSSPARSER)
#if !defined(QT_NO_CSSPARSER)
    if (!std::strcmp(key, "_ZNK4QCss13StyleSelector19previousSiblingNodeENS0_7NodePtrE")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_CSSPARSER)
#if !defined(QT_NO_CSSPARSER)
    if (!std::strcmp(key, "_ZNK4QCss13StyleSelector13duplicateNodeENS0_7NodePtrE")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_CSSPARSER)
#if !defined(QT_NO_CSSPARSER)
    if (!std::strcmp(key, "_ZNK4QCss13StyleSelector8freeNodeENS0_7NodePtrE")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_CSSPARSER)
    return false;
  }

#if !defined(QT_NO_CSSPARSER)
  //  bool QCss::StyleSelector::nodeNameEquals(NodePtr node, const QString
  //      &nodeName) const
  bool nodeNameEquals(
      QCss::StyleSelector::NodePtr node,
      const QString &nodeName) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQCss_StyleSelectorCall0 cuteCall = reinterpret_cast<CuteQCss_StyleSelectorCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, &node, &nodeName, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCss::StyleSelector::nodeNameEquals(node, nodeName);
  }
#endif  // !defined(QT_NO_CSSPARSER)

#if !defined(QT_NO_CSSPARSER)
  //  QString QCss::StyleSelector::attributeValue(NodePtr node, const
  //      QCss::AttributeSelector &aSelector) const
  QString attributeValue(
      QCss::StyleSelector::NodePtr node,
      const QCss::AttributeSelector &aSelector) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQCss_StyleSelectorCall1 cuteCall = reinterpret_cast<CuteQCss_StyleSelectorCall1>(taken[1]);
      QString * cuteGiven = cuteCall(this, &node, &aSelector, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QString();
  }
#endif  // !defined(QT_NO_CSSPARSER)

#if !defined(QT_NO_CSSPARSER)
  //  bool QCss::StyleSelector::hasAttributes(NodePtr node) const
  bool hasAttributes(QCss::StyleSelector::NodePtr node) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQCss_StyleSelectorCall2 cuteCall = reinterpret_cast<CuteQCss_StyleSelectorCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, &node, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }
#endif  // !defined(QT_NO_CSSPARSER)

#if !defined(QT_NO_CSSPARSER)
  //  QStringList QCss::StyleSelector::nodeIds(NodePtr node) const
  QStringList nodeIds(QCss::StyleSelector::NodePtr node) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQCss_StyleSelectorCall3 cuteCall = reinterpret_cast<CuteQCss_StyleSelectorCall3>(taken[3]);
      const QList<QString> * cuteGiven = cuteCall(this, &node, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QCss::StyleSelector::nodeIds(node);
  }
#endif  // !defined(QT_NO_CSSPARSER)

#if !defined(QT_NO_CSSPARSER)
  //  QStringList QCss::StyleSelector::nodeNames(NodePtr node) const
  QStringList nodeNames(QCss::StyleSelector::NodePtr node) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQCss_StyleSelectorCall4 cuteCall = reinterpret_cast<CuteQCss_StyleSelectorCall4>(taken[4]);
      const QList<QString> * cuteGiven = cuteCall(this, &node, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QStringList();
  }
#endif  // !defined(QT_NO_CSSPARSER)

#if !defined(QT_NO_CSSPARSER)
  //  bool QCss::StyleSelector::isNullNode(NodePtr node) const
  bool isNullNode(QCss::StyleSelector::NodePtr node) const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQCss_StyleSelectorCall5 cuteCall = reinterpret_cast<CuteQCss_StyleSelectorCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, &node, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }
#endif  // !defined(QT_NO_CSSPARSER)

#if !defined(QT_NO_CSSPARSER)
  //  NodePtr QCss::StyleSelector::parentNode(NodePtr node) const
  QCss::StyleSelector::NodePtr parentNode(
      QCss::StyleSelector::NodePtr node) const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQCss_StyleSelectorCall6 cuteCall = reinterpret_cast<CuteQCss_StyleSelectorCall6>(taken[6]);
      const QCss::StyleSelector::NodePtr * cuteGiven = cuteCall(this, &node, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QCss::StyleSelector::NodePtr();
  }
#endif  // !defined(QT_NO_CSSPARSER)

#if !defined(QT_NO_CSSPARSER)
  //  NodePtr QCss::StyleSelector::previousSiblingNode(NodePtr node) const
  QCss::StyleSelector::NodePtr previousSiblingNode(
      QCss::StyleSelector::NodePtr node) const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQCss_StyleSelectorCall7 cuteCall = reinterpret_cast<CuteQCss_StyleSelectorCall7>(taken[7]);
      const QCss::StyleSelector::NodePtr * cuteGiven = cuteCall(this, &node, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QCss::StyleSelector::NodePtr();
  }
#endif  // !defined(QT_NO_CSSPARSER)

#if !defined(QT_NO_CSSPARSER)
  //  NodePtr QCss::StyleSelector::duplicateNode(NodePtr node) const
  QCss::StyleSelector::NodePtr duplicateNode(
      QCss::StyleSelector::NodePtr node) const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQCss_StyleSelectorCall8 cuteCall = reinterpret_cast<CuteQCss_StyleSelectorCall8>(taken[8]);
      const QCss::StyleSelector::NodePtr * cuteGiven = cuteCall(this, &node, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QCss::StyleSelector::NodePtr();
  }
#endif  // !defined(QT_NO_CSSPARSER)

#if !defined(QT_NO_CSSPARSER)
  //  void QCss::StyleSelector::freeNode(NodePtr node) const
  void freeNode(QCss::StyleSelector::NodePtr node) const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQCss_StyleSelectorCall9 cuteCall = reinterpret_cast<CuteQCss_StyleSelectorCall9>(taken[9]);
      cuteCall(this, &node, &cuteHandled);
      if (cuteHandled) return;
    }
  }
#endif  // !defined(QT_NO_CSSPARSER)
};

//  QCss::StyleSelector::~StyleSelector()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QCss13StyleSelectorD1Ev(QCss::StyleSelector *self) {
  delete self;
}

//  QList<StyleRule> QCss::StyleSelector::styleRulesForNode(NodePtr node)
extern "C" Q_DECL_EXPORT
QList<QCss::StyleRule> *ritual_ZN4QCss13StyleSelector17styleRulesForNodeENS0_7NodePtrE(
    QCss::StyleSelector *self,
    const QCss::StyleSelector::NodePtr *node) {
  return new QList<QCss::StyleRule>(self->styleRulesForNode(*node));
}

//  QList<Declaration> QCss::StyleSelector::declarationsForNode(NodePtr node,
//      const char *extraPseudo)
extern "C" Q_DECL_EXPORT
QList<QCss::Declaration> *ritual_ZN4QCss13StyleSelector19declarationsForNodeENS0_7NodePtrEPKc(
    QCss::StyleSelector *self,
    const QCss::StyleSelector::NodePtr *node,
    const char *extraPseudo) {
  return new QList<QCss::Declaration>(
      self->declarationsForNode(
          *node,
          extraPseudo));
}

//  bool QCss::StyleSelector::nodeNameEquals(NodePtr node, const QString
//      &nodeName) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK4QCss13StyleSelector14nodeNameEqualsENS0_7NodePtrERK7QString(
    const QCss::StyleSelector *self,
    const QCss::StyleSelector::NodePtr *node,
    const QString *nodeName) {
  return self->nodeNameEquals(*node, *nodeName);
}

//  QString QCss::StyleSelector::attributeValue(NodePtr node, const
//      QCss::AttributeSelector &aSelector) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK4QCss13StyleSelector14attributeValueENS0_7NodePtrERKNS_17AttributeSelectorE(
    const QCss::StyleSelector *self,
    const QCss::StyleSelector::NodePtr *node,
    const QCss::AttributeSelector *aSelector) {
  return new QString(self->attributeValue(*node, *aSelector));
}

//  bool QCss::StyleSelector::hasAttributes(NodePtr node) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK4QCss13StyleSelector13hasAttributesENS0_7NodePtrE(
    const QCss::StyleSelector *self,
    const QCss::StyleSelector::NodePtr *node) {
  return self->hasAttributes(*node);
}

//  QStringList QCss::StyleSelector::nodeIds(NodePtr node) const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK4QCss13StyleSelector7nodeIdsENS0_7NodePtrE(
    const QCss::StyleSelector *self,
    const QCss::StyleSelector::NodePtr *node) {
  return new QList<QString>(self->nodeIds(*node));
}

//  QStringList QCss::StyleSelector::nodeNames(NodePtr node) const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK4QCss13StyleSelector9nodeNamesENS0_7NodePtrE(
    const QCss::StyleSelector *self,
    const QCss::StyleSelector::NodePtr *node) {
  return new QList<QString>(self->nodeNames(*node));
}

//  bool QCss::StyleSelector::isNullNode(NodePtr node) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK4QCss13StyleSelector10isNullNodeENS0_7NodePtrE(
    const QCss::StyleSelector *self,
    const QCss::StyleSelector::NodePtr *node) {
  return self->isNullNode(*node);
}

//  NodePtr QCss::StyleSelector::parentNode(NodePtr node) const
extern "C" Q_DECL_EXPORT
QCss::StyleSelector::NodePtr *ritual_ZNK4QCss13StyleSelector10parentNodeENS0_7NodePtrE(
    const QCss::StyleSelector *self,
    const QCss::StyleSelector::NodePtr *node) {
  return new QCss::StyleSelector::NodePtr(self->parentNode(*node));
}

//  NodePtr QCss::StyleSelector::previousSiblingNode(NodePtr node) const
extern "C" Q_DECL_EXPORT
QCss::StyleSelector::NodePtr *ritual_ZNK4QCss13StyleSelector19previousSiblingNodeENS0_7NodePtrE(
    const QCss::StyleSelector *self,
    const QCss::StyleSelector::NodePtr *node) {
  return new QCss::StyleSelector::NodePtr(self->previousSiblingNode(*node));
}

//  NodePtr QCss::StyleSelector::duplicateNode(NodePtr node) const
extern "C" Q_DECL_EXPORT
QCss::StyleSelector::NodePtr *ritual_ZNK4QCss13StyleSelector13duplicateNodeENS0_7NodePtrE(
    const QCss::StyleSelector *self,
    const QCss::StyleSelector::NodePtr *node) {
  return new QCss::StyleSelector::NodePtr(self->duplicateNode(*node));
}

//  void QCss::StyleSelector::freeNode(NodePtr node) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK4QCss13StyleSelector8freeNodeENS0_7NodePtrE(
    const QCss::StyleSelector *self,
    const QCss::StyleSelector::NodePtr *node) {
  self->freeNode(*node);
}

//  void QCss::StyleSelector::matchRule(NodePtr node, const StyleRule &rules,
//      StyleSheetOrigin origin, int depth, std::multimap<uint64_t,
//      StyleRule> *weightedRules) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK4QCss13StyleSelector9matchRuleENS0_7NodePtrERKNS_9StyleRuleENS_16StyleSheetOriginEiPSt8multimapImS2_St4lessImESaISt4pairIKmS2_EEE(
    const QCss::StyleSelector *self,
    const QCss::StyleSelector::NodePtr *node,
    const QCss::StyleRule *rules,
    QCss::StyleSheetOrigin origin,
    int depth,
    std::multimap<uint64_t, QCss::StyleRule> *weightedRules) {
  self->matchRule(*node, *rules, origin, depth, weightedRules);
}

//  bool QCss::StyleSelector::selectorMatches(const Selector &rule, NodePtr
//      node) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK4QCss13StyleSelector15selectorMatchesERKNS_8SelectorENS0_7NodePtrE(
    const QCss::StyleSelector *self,
    const QCss::Selector *rule,
    const QCss::StyleSelector::NodePtr *node) {
  return self->selectorMatches(*rule, *node);
}

//  bool QCss::StyleSelector::basicSelectorMatches(const BasicSelector &rule,
//      NodePtr node) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK4QCss13StyleSelector20basicSelectorMatchesERKNS_13BasicSelectorENS0_7NodePtrE(
    const QCss::StyleSelector *self,
    const QCss::BasicSelector *rule,
    const QCss::StyleSelector::NodePtr *node) {
  return self->basicSelectorMatches(*rule, *node);
}

//  a Python function taken by a CuteQCss_StyleSelector, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QCss_StyleSelector(
    QCss::StyleSelector *self,
    const char *key,
    void *call) {
  return static_cast<CuteQCss_StyleSelector *>(self)->take(key, call);
}

//  bool QCss::StyleSelector::nodeNameEquals(NodePtr node, const QString
//      &nodeName) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK4QCss13StyleSelector14nodeNameEqualsENS0_7NodePtrERK7QString(
    const QCss::StyleSelector *self,
    const QCss::StyleSelector::NodePtr *node,
    const QString *nodeName) {
  return self->QCss::StyleSelector::nodeNameEquals(*node, *nodeName);
}

//  a QList<QCss::StyleRule> a ritual of QCss::StyleSelector gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QCss_StyleSelector__QList_QCss_StyleRule(
    QList<QCss::StyleRule> *self) {
  delete self;
}

//  a QList<QCss::Declaration> a ritual of QCss::StyleSelector gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QCss_StyleSelector__QList_QCss_Declaration(
    QList<QCss::Declaration> *self) {
  delete self;
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(cssparser)
#if !defined(QT_NO_CSSPARSER)

//  reads the data member QList<StyleSheet> QCss::StyleSelector::styleSheets
extern "C" Q_DECL_EXPORT
QList<QCss::StyleSheet> *ritual_get_4QCss13StyleSelector11styleSheets(
    QCss::StyleSelector *self) {
  return &self->styleSheets;
}

//  writes the data member QList<StyleSheet> QCss::StyleSelector::styleSheets
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss13StyleSelector11styleSheets(
    QCss::StyleSelector *self,
    const QList<QCss::StyleSheet> *value) {
  self->styleSheets = *value;
}

//  reads the data member QString QCss::StyleSelector::medium
extern "C" Q_DECL_EXPORT
QString *ritual_get_4QCss13StyleSelector6medium(QCss::StyleSelector *self) {
  return new QString(self->medium);
}

//  writes the data member QString QCss::StyleSelector::medium
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss13StyleSelector6medium(
    QCss::StyleSelector *self,
    const QString *value) {
  self->medium = *value;
}

//  reads the data member Qt::CaseSensitivity
//      QCss::StyleSelector::nameCaseSensitivity
extern "C" Q_DECL_EXPORT
Qt::CaseSensitivity ritual_get_4QCss13StyleSelector19nameCaseSensitivity(
    QCss::StyleSelector *self) {
  return self->nameCaseSensitivity;
}

//  writes the data member Qt::CaseSensitivity
//      QCss::StyleSelector::nameCaseSensitivity
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss13StyleSelector19nameCaseSensitivity(
    QCss::StyleSelector *self,
    Qt::CaseSensitivity value) {
  self->nameCaseSensitivity = value;
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(cssparser)
#if !defined(QT_NO_CSSPARSER)

//  QCss::StyleSelector::StyleSelector()
extern "C" Q_DECL_EXPORT
QCss::StyleSelector *ritual_ZN4QCss13StyleSelectorC1Ev() {
  return new CuteQCss_StyleSelector();
}

//  QStringList QCss::StyleSelector::nodeIds(NodePtr node) const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_own_ZNK4QCss13StyleSelector7nodeIdsENS0_7NodePtrE(
    const QCss::StyleSelector *self,
    const QCss::StyleSelector::NodePtr *node) {
  return new QList<QString>(self->QCss::StyleSelector::nodeIds(*node));
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(cssparser)
#if !defined(QT_NO_CSSPARSER)

//  the QMetaType of QCss::StyleSelector, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCss_StyleSelector() {
  return new QMetaType(QMetaType::fromType<QCss::StyleSelector>());
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)
