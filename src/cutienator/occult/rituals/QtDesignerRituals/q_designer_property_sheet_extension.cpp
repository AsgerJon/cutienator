//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/propertysheet.h, Qt 6.12.0. Changes made here are lost.
#include <QtDesigner/propertysheet.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <cstring>
#include <QtCore/qmetatype.h>

//  A QDesignerPropertySheetExtension that Python can take functions over in. Every QDesignerPropertySheetExtension
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQDesignerPropertySheetExtensionCall0)(const void *, int *);
typedef int (*CuteQDesignerPropertySheetExtensionCall1)(const void *, const QString *, int *);
typedef QString * (*CuteQDesignerPropertySheetExtensionCall2)(const void *, int, int *);
typedef QString * (*CuteQDesignerPropertySheetExtensionCall3)(const void *, int, int *);
typedef void (*CuteQDesignerPropertySheetExtensionCall4)(const void *, int, const QString *, int *);
typedef bool (*CuteQDesignerPropertySheetExtensionCall5)(const void *, int, int *);
typedef bool (*CuteQDesignerPropertySheetExtensionCall6)(const void *, int, int *);
typedef bool (*CuteQDesignerPropertySheetExtensionCall7)(const void *, int, int *);
typedef void (*CuteQDesignerPropertySheetExtensionCall8)(const void *, int, bool, int *);
typedef bool (*CuteQDesignerPropertySheetExtensionCall9)(const void *, int, int *);
typedef void (*CuteQDesignerPropertySheetExtensionCall10)(const void *, int, bool, int *);
typedef const QVariant * (*CuteQDesignerPropertySheetExtensionCall11)(const void *, int, int *);
typedef void (*CuteQDesignerPropertySheetExtensionCall12)(const void *, int, const QVariant *, int *);
typedef bool (*CuteQDesignerPropertySheetExtensionCall13)(const void *, int, int *);
typedef void (*CuteQDesignerPropertySheetExtensionCall14)(const void *, int, bool, int *);
typedef bool (*CuteQDesignerPropertySheetExtensionCall15)(const void *, int, int *);
class CuteQDesignerPropertySheetExtension : public QDesignerPropertySheetExtension {
public:
  using QDesignerPropertySheetExtension::QDesignerPropertySheetExtension;
  void *taken[16] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK31QDesignerPropertySheetExtension5countEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK31QDesignerPropertySheetExtension7indexOfERK7QString")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK31QDesignerPropertySheetExtension12propertyNameEi")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK31QDesignerPropertySheetExtension13propertyGroupEi")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN31QDesignerPropertySheetExtension16setPropertyGroupEiRK7QString")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK31QDesignerPropertySheetExtension8hasResetEi")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN31QDesignerPropertySheetExtension5resetEi")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK31QDesignerPropertySheetExtension9isVisibleEi")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN31QDesignerPropertySheetExtension10setVisibleEib")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK31QDesignerPropertySheetExtension11isAttributeEi")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN31QDesignerPropertySheetExtension12setAttributeEib")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK31QDesignerPropertySheetExtension8propertyEi")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN31QDesignerPropertySheetExtension11setPropertyEiRK8QVariant")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK31QDesignerPropertySheetExtension9isChangedEi")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN31QDesignerPropertySheetExtension10setChangedEib")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK31QDesignerPropertySheetExtension9isEnabledEi")) {
      taken[15] = call;
      return true;
    }
    return false;
  }

  //  int QDesignerPropertySheetExtension::count() const
  int count() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQDesignerPropertySheetExtensionCall0 cuteCall = reinterpret_cast<CuteQDesignerPropertySheetExtensionCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return int();
  }

  //  int QDesignerPropertySheetExtension::indexOf(const QString &name)
  //      const
  int indexOf(const QString &name) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQDesignerPropertySheetExtensionCall1 cuteCall = reinterpret_cast<CuteQDesignerPropertySheetExtensionCall1>(taken[1]);
      int cuteGiven = cuteCall(this, &name, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return int();
  }

  //  QString QDesignerPropertySheetExtension::propertyName(int index)
  //      const
  QString propertyName(int index) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQDesignerPropertySheetExtensionCall2 cuteCall = reinterpret_cast<CuteQDesignerPropertySheetExtensionCall2>(taken[2]);
      QString * cuteGiven = cuteCall(this, index, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QString();
  }

  //  QString QDesignerPropertySheetExtension::propertyGroup(int index)
  //      const
  QString propertyGroup(int index) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQDesignerPropertySheetExtensionCall3 cuteCall = reinterpret_cast<CuteQDesignerPropertySheetExtensionCall3>(taken[3]);
      QString * cuteGiven = cuteCall(this, index, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QString();
  }

  //  void QDesignerPropertySheetExtension::setPropertyGroup(int index,
  //      const QString &group)
  void setPropertyGroup(int index, const QString &group) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQDesignerPropertySheetExtensionCall4 cuteCall = reinterpret_cast<CuteQDesignerPropertySheetExtensionCall4>(taken[4]);
      cuteCall(this, index, &group, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  bool QDesignerPropertySheetExtension::hasReset(int index) const
  bool hasReset(int index) const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQDesignerPropertySheetExtensionCall5 cuteCall = reinterpret_cast<CuteQDesignerPropertySheetExtensionCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, index, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  bool QDesignerPropertySheetExtension::reset(int index)
  bool reset(int index) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQDesignerPropertySheetExtensionCall6 cuteCall = reinterpret_cast<CuteQDesignerPropertySheetExtensionCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, index, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  bool QDesignerPropertySheetExtension::isVisible(int index) const
  bool isVisible(int index) const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQDesignerPropertySheetExtensionCall7 cuteCall = reinterpret_cast<CuteQDesignerPropertySheetExtensionCall7>(taken[7]);
      bool cuteGiven = cuteCall(this, index, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  void QDesignerPropertySheetExtension::setVisible(int index, bool b)
  void setVisible(int index, bool b) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQDesignerPropertySheetExtensionCall8 cuteCall = reinterpret_cast<CuteQDesignerPropertySheetExtensionCall8>(taken[8]);
      cuteCall(this, index, b, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  bool QDesignerPropertySheetExtension::isAttribute(int index) const
  bool isAttribute(int index) const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQDesignerPropertySheetExtensionCall9 cuteCall = reinterpret_cast<CuteQDesignerPropertySheetExtensionCall9>(taken[9]);
      bool cuteGiven = cuteCall(this, index, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  void QDesignerPropertySheetExtension::setAttribute(int index, bool b)
  void setAttribute(int index, bool b) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQDesignerPropertySheetExtensionCall10 cuteCall = reinterpret_cast<CuteQDesignerPropertySheetExtensionCall10>(taken[10]);
      cuteCall(this, index, b, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  QVariant QDesignerPropertySheetExtension::property(int index) const
  QVariant property(int index) const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQDesignerPropertySheetExtensionCall11 cuteCall = reinterpret_cast<CuteQDesignerPropertySheetExtensionCall11>(taken[11]);
      const QVariant * cuteGiven = cuteCall(this, index, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QVariant();
  }

  //  void QDesignerPropertySheetExtension::setProperty(int index, const
  //      QVariant &value)
  void setProperty(int index, const QVariant &value) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQDesignerPropertySheetExtensionCall12 cuteCall = reinterpret_cast<CuteQDesignerPropertySheetExtensionCall12>(taken[12]);
      cuteCall(this, index, &value, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  bool QDesignerPropertySheetExtension::isChanged(int index) const
  bool isChanged(int index) const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQDesignerPropertySheetExtensionCall13 cuteCall = reinterpret_cast<CuteQDesignerPropertySheetExtensionCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, index, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  void QDesignerPropertySheetExtension::setChanged(int index, bool
  //      changed)
  void setChanged(int index, bool changed) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQDesignerPropertySheetExtensionCall14 cuteCall = reinterpret_cast<CuteQDesignerPropertySheetExtensionCall14>(taken[14]);
      cuteCall(this, index, changed, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  bool QDesignerPropertySheetExtension::isEnabled(int index) const
  bool isEnabled(int index) const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQDesignerPropertySheetExtensionCall15 cuteCall = reinterpret_cast<CuteQDesignerPropertySheetExtensionCall15>(taken[15]);
      bool cuteGiven = cuteCall(this, index, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }
};

//  QDesignerPropertySheetExtension::QDesignerPropertySheetExtension()
extern "C" Q_DECL_EXPORT
QDesignerPropertySheetExtension *ritual_ZN31QDesignerPropertySheetExtensionC1Ev() {
  return new CuteQDesignerPropertySheetExtension();
}

//  QDesignerPropertySheetExtension::~QDesignerPropertySheetExtension()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QDesignerPropertySheetExtensionD1Ev(
    QDesignerPropertySheetExtension *self) {
  delete self;
}

//  int QDesignerPropertySheetExtension::count() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK31QDesignerPropertySheetExtension5countEv(
    const QDesignerPropertySheetExtension *self) {
  return self->count();
}

//  int QDesignerPropertySheetExtension::indexOf(const QString &name) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK31QDesignerPropertySheetExtension7indexOfERK7QString(
    const QDesignerPropertySheetExtension *self,
    const QString *name) {
  return self->indexOf(*name);
}

//  QString QDesignerPropertySheetExtension::propertyName(int index) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK31QDesignerPropertySheetExtension12propertyNameEi(
    const QDesignerPropertySheetExtension *self,
    int index) {
  return new QString(self->propertyName(index));
}

//  QString QDesignerPropertySheetExtension::propertyGroup(int index) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK31QDesignerPropertySheetExtension13propertyGroupEi(
    const QDesignerPropertySheetExtension *self,
    int index) {
  return new QString(self->propertyGroup(index));
}

//  void QDesignerPropertySheetExtension::setPropertyGroup(int index, const
//      QString &group)
extern "C" Q_DECL_EXPORT
void ritual_ZN31QDesignerPropertySheetExtension16setPropertyGroupEiRK7QString(
    QDesignerPropertySheetExtension *self,
    int index,
    const QString *group) {
  self->setPropertyGroup(index, *group);
}

//  bool QDesignerPropertySheetExtension::hasReset(int index) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK31QDesignerPropertySheetExtension8hasResetEi(
    const QDesignerPropertySheetExtension *self,
    int index) {
  return self->hasReset(index);
}

//  bool QDesignerPropertySheetExtension::reset(int index)
extern "C" Q_DECL_EXPORT
bool ritual_ZN31QDesignerPropertySheetExtension5resetEi(
    QDesignerPropertySheetExtension *self,
    int index) {
  return self->reset(index);
}

//  bool QDesignerPropertySheetExtension::isVisible(int index) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK31QDesignerPropertySheetExtension9isVisibleEi(
    const QDesignerPropertySheetExtension *self,
    int index) {
  return self->isVisible(index);
}

//  void QDesignerPropertySheetExtension::setVisible(int index, bool b)
extern "C" Q_DECL_EXPORT
void ritual_ZN31QDesignerPropertySheetExtension10setVisibleEib(
    QDesignerPropertySheetExtension *self,
    int index,
    bool b) {
  self->setVisible(index, b);
}

//  bool QDesignerPropertySheetExtension::isAttribute(int index) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK31QDesignerPropertySheetExtension11isAttributeEi(
    const QDesignerPropertySheetExtension *self,
    int index) {
  return self->isAttribute(index);
}

//  void QDesignerPropertySheetExtension::setAttribute(int index, bool b)
extern "C" Q_DECL_EXPORT
void ritual_ZN31QDesignerPropertySheetExtension12setAttributeEib(
    QDesignerPropertySheetExtension *self,
    int index,
    bool b) {
  self->setAttribute(index, b);
}

//  QVariant QDesignerPropertySheetExtension::property(int index) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK31QDesignerPropertySheetExtension8propertyEi(
    const QDesignerPropertySheetExtension *self,
    int index) {
  return new QVariant(self->property(index));
}

//  void QDesignerPropertySheetExtension::setProperty(int index, const
//      QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN31QDesignerPropertySheetExtension11setPropertyEiRK8QVariant(
    QDesignerPropertySheetExtension *self,
    int index,
    const QVariant *value) {
  self->setProperty(index, *value);
}

//  bool QDesignerPropertySheetExtension::isChanged(int index) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK31QDesignerPropertySheetExtension9isChangedEi(
    const QDesignerPropertySheetExtension *self,
    int index) {
  return self->isChanged(index);
}

//  void QDesignerPropertySheetExtension::setChanged(int index, bool changed)
extern "C" Q_DECL_EXPORT
void ritual_ZN31QDesignerPropertySheetExtension10setChangedEib(
    QDesignerPropertySheetExtension *self,
    int index,
    bool changed) {
  self->setChanged(index, changed);
}

//  bool QDesignerPropertySheetExtension::isEnabled(int index) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK31QDesignerPropertySheetExtension9isEnabledEi(
    const QDesignerPropertySheetExtension *self,
    int index) {
  return self->isEnabled(index);
}

//  a Python function taken by a CuteQDesignerPropertySheetExtension, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDesignerPropertySheetExtension(
    QDesignerPropertySheetExtension *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDesignerPropertySheetExtension *>(self)->take(key, call);
}

//  the QMetaType of QDesignerPropertySheetExtension, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDesignerPropertySheetExtension() {
  return new QMetaType(QMetaType::fromType<QDesignerPropertySheetExtension>());
}
