//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/abstractwidgetdatabase.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtDesigner/abstractwidgetdatabase.h>
#include <QtCore/qstring.h>
#include <QtGui/qicon.h>
#include <QtCore/qvariant.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QDesignerWidgetDataBaseItemInterface that Python can take functions over in. Every QDesignerWidgetDataBaseItemInterface
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef QString * (*CuteQDesignerWidgetDataBaseItemInterfaceCall0)(const void *, int *);
typedef void (*CuteQDesignerWidgetDataBaseItemInterfaceCall1)(const void *, const QString *, int *);
typedef QString * (*CuteQDesignerWidgetDataBaseItemInterfaceCall2)(const void *, int *);
typedef void (*CuteQDesignerWidgetDataBaseItemInterfaceCall3)(const void *, const QString *, int *);
typedef QString * (*CuteQDesignerWidgetDataBaseItemInterfaceCall4)(const void *, int *);
typedef void (*CuteQDesignerWidgetDataBaseItemInterfaceCall5)(const void *, const QString *, int *);
typedef QString * (*CuteQDesignerWidgetDataBaseItemInterfaceCall6)(const void *, int *);
typedef void (*CuteQDesignerWidgetDataBaseItemInterfaceCall7)(const void *, const QString *, int *);
typedef QString * (*CuteQDesignerWidgetDataBaseItemInterfaceCall8)(const void *, int *);
typedef void (*CuteQDesignerWidgetDataBaseItemInterfaceCall9)(const void *, const QString *, int *);
typedef const QIcon * (*CuteQDesignerWidgetDataBaseItemInterfaceCall10)(const void *, int *);
typedef void (*CuteQDesignerWidgetDataBaseItemInterfaceCall11)(const void *, const QIcon *, int *);
typedef bool (*CuteQDesignerWidgetDataBaseItemInterfaceCall12)(const void *, int *);
typedef void (*CuteQDesignerWidgetDataBaseItemInterfaceCall13)(const void *, bool, int *);
typedef bool (*CuteQDesignerWidgetDataBaseItemInterfaceCall14)(const void *, int *);
typedef void (*CuteQDesignerWidgetDataBaseItemInterfaceCall15)(const void *, bool, int *);
typedef bool (*CuteQDesignerWidgetDataBaseItemInterfaceCall16)(const void *, int *);
typedef void (*CuteQDesignerWidgetDataBaseItemInterfaceCall17)(const void *, bool, int *);
typedef QString * (*CuteQDesignerWidgetDataBaseItemInterfaceCall18)(const void *, int *);
typedef void (*CuteQDesignerWidgetDataBaseItemInterfaceCall19)(const void *, const QString *, int *);
typedef bool (*CuteQDesignerWidgetDataBaseItemInterfaceCall20)(const void *, int *);
typedef void (*CuteQDesignerWidgetDataBaseItemInterfaceCall21)(const void *, bool, int *);
typedef QString * (*CuteQDesignerWidgetDataBaseItemInterfaceCall22)(const void *, int *);
typedef void (*CuteQDesignerWidgetDataBaseItemInterfaceCall23)(const void *, const QString *, int *);
typedef void (*CuteQDesignerWidgetDataBaseItemInterfaceCall24)(const void *, const QList<QVariant> *, int *);
typedef const QList<QVariant> * (*CuteQDesignerWidgetDataBaseItemInterfaceCall25)(const void *, int *);
class CuteQDesignerWidgetDataBaseItemInterface : public QDesignerWidgetDataBaseItemInterface {
public:
  using QDesignerWidgetDataBaseItemInterface::QDesignerWidgetDataBaseItemInterface;
  void *taken[26] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK36QDesignerWidgetDataBaseItemInterface4nameEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN36QDesignerWidgetDataBaseItemInterface7setNameERK7QString")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK36QDesignerWidgetDataBaseItemInterface5groupEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN36QDesignerWidgetDataBaseItemInterface8setGroupERK7QString")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK36QDesignerWidgetDataBaseItemInterface7toolTipEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN36QDesignerWidgetDataBaseItemInterface10setToolTipERK7QString")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK36QDesignerWidgetDataBaseItemInterface9whatsThisEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN36QDesignerWidgetDataBaseItemInterface12setWhatsThisERK7QString")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK36QDesignerWidgetDataBaseItemInterface11includeFileEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN36QDesignerWidgetDataBaseItemInterface14setIncludeFileERK7QString")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK36QDesignerWidgetDataBaseItemInterface4iconEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN36QDesignerWidgetDataBaseItemInterface7setIconERK5QIcon")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK36QDesignerWidgetDataBaseItemInterface8isCompatEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN36QDesignerWidgetDataBaseItemInterface9setCompatEb")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK36QDesignerWidgetDataBaseItemInterface11isContainerEv")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN36QDesignerWidgetDataBaseItemInterface12setContainerEb")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK36QDesignerWidgetDataBaseItemInterface8isCustomEv")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN36QDesignerWidgetDataBaseItemInterface9setCustomEb")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK36QDesignerWidgetDataBaseItemInterface10pluginPathEv")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN36QDesignerWidgetDataBaseItemInterface13setPluginPathERK7QString")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK36QDesignerWidgetDataBaseItemInterface10isPromotedEv")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN36QDesignerWidgetDataBaseItemInterface11setPromotedEb")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK36QDesignerWidgetDataBaseItemInterface7extendsEv")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN36QDesignerWidgetDataBaseItemInterface10setExtendsERK7QString")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN36QDesignerWidgetDataBaseItemInterface24setDefaultPropertyValuesERK5QListI8QVariantE")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK36QDesignerWidgetDataBaseItemInterface21defaultPropertyValuesEv")) {
      taken[25] = call;
      return true;
    }
    return false;
  }

  //  QString QDesignerWidgetDataBaseItemInterface::name() const
  QString name() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQDesignerWidgetDataBaseItemInterfaceCall0 cuteCall = reinterpret_cast<CuteQDesignerWidgetDataBaseItemInterfaceCall0>(taken[0]);
      QString * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QString();
  }

  //  void QDesignerWidgetDataBaseItemInterface::setName(const QString
  //      &name)
  void setName(const QString &name) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQDesignerWidgetDataBaseItemInterfaceCall1 cuteCall = reinterpret_cast<CuteQDesignerWidgetDataBaseItemInterfaceCall1>(taken[1]);
      cuteCall(this, &name, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  QString QDesignerWidgetDataBaseItemInterface::group() const
  QString group() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQDesignerWidgetDataBaseItemInterfaceCall2 cuteCall = reinterpret_cast<CuteQDesignerWidgetDataBaseItemInterfaceCall2>(taken[2]);
      QString * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QString();
  }

  //  void QDesignerWidgetDataBaseItemInterface::setGroup(const QString
  //      &group)
  void setGroup(const QString &group) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQDesignerWidgetDataBaseItemInterfaceCall3 cuteCall = reinterpret_cast<CuteQDesignerWidgetDataBaseItemInterfaceCall3>(taken[3]);
      cuteCall(this, &group, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  QString QDesignerWidgetDataBaseItemInterface::toolTip() const
  QString toolTip() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQDesignerWidgetDataBaseItemInterfaceCall4 cuteCall = reinterpret_cast<CuteQDesignerWidgetDataBaseItemInterfaceCall4>(taken[4]);
      QString * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QString();
  }

  //  void QDesignerWidgetDataBaseItemInterface::setToolTip(const QString
  //      &toolTip)
  void setToolTip(const QString &toolTip) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQDesignerWidgetDataBaseItemInterfaceCall5 cuteCall = reinterpret_cast<CuteQDesignerWidgetDataBaseItemInterfaceCall5>(taken[5]);
      cuteCall(this, &toolTip, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  QString QDesignerWidgetDataBaseItemInterface::whatsThis() const
  QString whatsThis() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQDesignerWidgetDataBaseItemInterfaceCall6 cuteCall = reinterpret_cast<CuteQDesignerWidgetDataBaseItemInterfaceCall6>(taken[6]);
      QString * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QString();
  }

  //  void QDesignerWidgetDataBaseItemInterface::setWhatsThis(const QString
  //      &whatsThis)
  void setWhatsThis(const QString &whatsThis) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQDesignerWidgetDataBaseItemInterfaceCall7 cuteCall = reinterpret_cast<CuteQDesignerWidgetDataBaseItemInterfaceCall7>(taken[7]);
      cuteCall(this, &whatsThis, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  QString QDesignerWidgetDataBaseItemInterface::includeFile() const
  QString includeFile() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQDesignerWidgetDataBaseItemInterfaceCall8 cuteCall = reinterpret_cast<CuteQDesignerWidgetDataBaseItemInterfaceCall8>(taken[8]);
      QString * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QString();
  }

  //  void QDesignerWidgetDataBaseItemInterface::setIncludeFile(const
  //      QString &includeFile)
  void setIncludeFile(const QString &includeFile) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQDesignerWidgetDataBaseItemInterfaceCall9 cuteCall = reinterpret_cast<CuteQDesignerWidgetDataBaseItemInterfaceCall9>(taken[9]);
      cuteCall(this, &includeFile, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  QIcon QDesignerWidgetDataBaseItemInterface::icon() const
  QIcon icon() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQDesignerWidgetDataBaseItemInterfaceCall10 cuteCall = reinterpret_cast<CuteQDesignerWidgetDataBaseItemInterfaceCall10>(taken[10]);
      const QIcon * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QIcon();
  }

  //  void QDesignerWidgetDataBaseItemInterface::setIcon(const QIcon &icon)
  void setIcon(const QIcon &icon) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQDesignerWidgetDataBaseItemInterfaceCall11 cuteCall = reinterpret_cast<CuteQDesignerWidgetDataBaseItemInterfaceCall11>(taken[11]);
      cuteCall(this, &icon, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  bool QDesignerWidgetDataBaseItemInterface::isCompat() const
  bool isCompat() const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQDesignerWidgetDataBaseItemInterfaceCall12 cuteCall = reinterpret_cast<CuteQDesignerWidgetDataBaseItemInterfaceCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  void QDesignerWidgetDataBaseItemInterface::setCompat(bool compat)
  void setCompat(bool compat) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQDesignerWidgetDataBaseItemInterfaceCall13 cuteCall = reinterpret_cast<CuteQDesignerWidgetDataBaseItemInterfaceCall13>(taken[13]);
      cuteCall(this, compat, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  bool QDesignerWidgetDataBaseItemInterface::isContainer() const
  bool isContainer() const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQDesignerWidgetDataBaseItemInterfaceCall14 cuteCall = reinterpret_cast<CuteQDesignerWidgetDataBaseItemInterfaceCall14>(taken[14]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  void QDesignerWidgetDataBaseItemInterface::setContainer(bool
  //      container)
  void setContainer(bool container) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQDesignerWidgetDataBaseItemInterfaceCall15 cuteCall = reinterpret_cast<CuteQDesignerWidgetDataBaseItemInterfaceCall15>(taken[15]);
      cuteCall(this, container, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  bool QDesignerWidgetDataBaseItemInterface::isCustom() const
  bool isCustom() const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQDesignerWidgetDataBaseItemInterfaceCall16 cuteCall = reinterpret_cast<CuteQDesignerWidgetDataBaseItemInterfaceCall16>(taken[16]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  void QDesignerWidgetDataBaseItemInterface::setCustom(bool custom)
  void setCustom(bool custom) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQDesignerWidgetDataBaseItemInterfaceCall17 cuteCall = reinterpret_cast<CuteQDesignerWidgetDataBaseItemInterfaceCall17>(taken[17]);
      cuteCall(this, custom, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  QString QDesignerWidgetDataBaseItemInterface::pluginPath() const
  QString pluginPath() const override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQDesignerWidgetDataBaseItemInterfaceCall18 cuteCall = reinterpret_cast<CuteQDesignerWidgetDataBaseItemInterfaceCall18>(taken[18]);
      QString * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QString();
  }

  //  void QDesignerWidgetDataBaseItemInterface::setPluginPath(const
  //      QString &path)
  void setPluginPath(const QString &path) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQDesignerWidgetDataBaseItemInterfaceCall19 cuteCall = reinterpret_cast<CuteQDesignerWidgetDataBaseItemInterfaceCall19>(taken[19]);
      cuteCall(this, &path, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  bool QDesignerWidgetDataBaseItemInterface::isPromoted() const
  bool isPromoted() const override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQDesignerWidgetDataBaseItemInterfaceCall20 cuteCall = reinterpret_cast<CuteQDesignerWidgetDataBaseItemInterfaceCall20>(taken[20]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  void QDesignerWidgetDataBaseItemInterface::setPromoted(bool b)
  void setPromoted(bool b) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQDesignerWidgetDataBaseItemInterfaceCall21 cuteCall = reinterpret_cast<CuteQDesignerWidgetDataBaseItemInterfaceCall21>(taken[21]);
      cuteCall(this, b, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  QString QDesignerWidgetDataBaseItemInterface::extends() const
  QString extends() const override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQDesignerWidgetDataBaseItemInterfaceCall22 cuteCall = reinterpret_cast<CuteQDesignerWidgetDataBaseItemInterfaceCall22>(taken[22]);
      QString * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QString();
  }

  //  void QDesignerWidgetDataBaseItemInterface::setExtends(const QString
  //      &s)
  void setExtends(const QString &s) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQDesignerWidgetDataBaseItemInterfaceCall23 cuteCall = reinterpret_cast<CuteQDesignerWidgetDataBaseItemInterfaceCall23>(taken[23]);
      cuteCall(this, &s, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void
  //      QDesignerWidgetDataBaseItemInterface::setDefaultPropertyValues(co
  //      nst QList<QVariant> &list)
  void setDefaultPropertyValues(const QList<QVariant> &list) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQDesignerWidgetDataBaseItemInterfaceCall24 cuteCall = reinterpret_cast<CuteQDesignerWidgetDataBaseItemInterfaceCall24>(taken[24]);
      cuteCall(this, &list, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  QList<QVariant>
  //      QDesignerWidgetDataBaseItemInterface::defaultPropertyValues()
  //      const
  QList<QVariant> defaultPropertyValues() const override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQDesignerWidgetDataBaseItemInterfaceCall25 cuteCall = reinterpret_cast<CuteQDesignerWidgetDataBaseItemInterfaceCall25>(taken[25]);
      const QList<QVariant> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QList<QVariant>();
  }
};

//  QDesignerWidgetDataBaseItemInterface::~QDesignerWidgetDataBaseItemInterfa
//      ce()
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDesignerWidgetDataBaseItemInterfaceD1Ev(
    QDesignerWidgetDataBaseItemInterface *self) {
  delete self;
}

//  QString QDesignerWidgetDataBaseItemInterface::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK36QDesignerWidgetDataBaseItemInterface4nameEv(
    const QDesignerWidgetDataBaseItemInterface *self) {
  return new QString(self->name());
}

//  void QDesignerWidgetDataBaseItemInterface::setName(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDesignerWidgetDataBaseItemInterface7setNameERK7QString(
    QDesignerWidgetDataBaseItemInterface *self,
    const QString *name) {
  self->setName(*name);
}

//  QString QDesignerWidgetDataBaseItemInterface::group() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK36QDesignerWidgetDataBaseItemInterface5groupEv(
    const QDesignerWidgetDataBaseItemInterface *self) {
  return new QString(self->group());
}

//  void QDesignerWidgetDataBaseItemInterface::setGroup(const QString &group)
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDesignerWidgetDataBaseItemInterface8setGroupERK7QString(
    QDesignerWidgetDataBaseItemInterface *self,
    const QString *group) {
  self->setGroup(*group);
}

//  QString QDesignerWidgetDataBaseItemInterface::toolTip() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK36QDesignerWidgetDataBaseItemInterface7toolTipEv(
    const QDesignerWidgetDataBaseItemInterface *self) {
  return new QString(self->toolTip());
}

//  void QDesignerWidgetDataBaseItemInterface::setToolTip(const QString
//      &toolTip)
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDesignerWidgetDataBaseItemInterface10setToolTipERK7QString(
    QDesignerWidgetDataBaseItemInterface *self,
    const QString *toolTip) {
  self->setToolTip(*toolTip);
}

//  QString QDesignerWidgetDataBaseItemInterface::whatsThis() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK36QDesignerWidgetDataBaseItemInterface9whatsThisEv(
    const QDesignerWidgetDataBaseItemInterface *self) {
  return new QString(self->whatsThis());
}

//  void QDesignerWidgetDataBaseItemInterface::setWhatsThis(const QString
//      &whatsThis)
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDesignerWidgetDataBaseItemInterface12setWhatsThisERK7QString(
    QDesignerWidgetDataBaseItemInterface *self,
    const QString *whatsThis) {
  self->setWhatsThis(*whatsThis);
}

//  QString QDesignerWidgetDataBaseItemInterface::includeFile() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK36QDesignerWidgetDataBaseItemInterface11includeFileEv(
    const QDesignerWidgetDataBaseItemInterface *self) {
  return new QString(self->includeFile());
}

//  void QDesignerWidgetDataBaseItemInterface::setIncludeFile(const QString
//      &includeFile)
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDesignerWidgetDataBaseItemInterface14setIncludeFileERK7QString(
    QDesignerWidgetDataBaseItemInterface *self,
    const QString *includeFile) {
  self->setIncludeFile(*includeFile);
}

//  QIcon QDesignerWidgetDataBaseItemInterface::icon() const
extern "C" Q_DECL_EXPORT
QIcon *ritual_ZNK36QDesignerWidgetDataBaseItemInterface4iconEv(
    const QDesignerWidgetDataBaseItemInterface *self) {
  return new QIcon(self->icon());
}

//  void QDesignerWidgetDataBaseItemInterface::setIcon(const QIcon &icon)
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDesignerWidgetDataBaseItemInterface7setIconERK5QIcon(
    QDesignerWidgetDataBaseItemInterface *self,
    const QIcon *icon) {
  self->setIcon(*icon);
}

//  bool QDesignerWidgetDataBaseItemInterface::isCompat() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK36QDesignerWidgetDataBaseItemInterface8isCompatEv(
    const QDesignerWidgetDataBaseItemInterface *self) {
  return self->isCompat();
}

//  void QDesignerWidgetDataBaseItemInterface::setCompat(bool compat)
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDesignerWidgetDataBaseItemInterface9setCompatEb(
    QDesignerWidgetDataBaseItemInterface *self,
    bool compat) {
  self->setCompat(compat);
}

//  bool QDesignerWidgetDataBaseItemInterface::isContainer() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK36QDesignerWidgetDataBaseItemInterface11isContainerEv(
    const QDesignerWidgetDataBaseItemInterface *self) {
  return self->isContainer();
}

//  void QDesignerWidgetDataBaseItemInterface::setContainer(bool container)
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDesignerWidgetDataBaseItemInterface12setContainerEb(
    QDesignerWidgetDataBaseItemInterface *self,
    bool container) {
  self->setContainer(container);
}

//  bool QDesignerWidgetDataBaseItemInterface::isCustom() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK36QDesignerWidgetDataBaseItemInterface8isCustomEv(
    const QDesignerWidgetDataBaseItemInterface *self) {
  return self->isCustom();
}

//  void QDesignerWidgetDataBaseItemInterface::setCustom(bool custom)
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDesignerWidgetDataBaseItemInterface9setCustomEb(
    QDesignerWidgetDataBaseItemInterface *self,
    bool custom) {
  self->setCustom(custom);
}

//  QString QDesignerWidgetDataBaseItemInterface::pluginPath() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK36QDesignerWidgetDataBaseItemInterface10pluginPathEv(
    const QDesignerWidgetDataBaseItemInterface *self) {
  return new QString(self->pluginPath());
}

//  void QDesignerWidgetDataBaseItemInterface::setPluginPath(const QString
//      &path)
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDesignerWidgetDataBaseItemInterface13setPluginPathERK7QString(
    QDesignerWidgetDataBaseItemInterface *self,
    const QString *path) {
  self->setPluginPath(*path);
}

//  bool QDesignerWidgetDataBaseItemInterface::isPromoted() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK36QDesignerWidgetDataBaseItemInterface10isPromotedEv(
    const QDesignerWidgetDataBaseItemInterface *self) {
  return self->isPromoted();
}

//  void QDesignerWidgetDataBaseItemInterface::setPromoted(bool b)
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDesignerWidgetDataBaseItemInterface11setPromotedEb(
    QDesignerWidgetDataBaseItemInterface *self,
    bool b) {
  self->setPromoted(b);
}

//  QString QDesignerWidgetDataBaseItemInterface::extends() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK36QDesignerWidgetDataBaseItemInterface7extendsEv(
    const QDesignerWidgetDataBaseItemInterface *self) {
  return new QString(self->extends());
}

//  void QDesignerWidgetDataBaseItemInterface::setExtends(const QString &s)
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDesignerWidgetDataBaseItemInterface10setExtendsERK7QString(
    QDesignerWidgetDataBaseItemInterface *self,
    const QString *s) {
  self->setExtends(*s);
}

//  void QDesignerWidgetDataBaseItemInterface::setDefaultPropertyValues(const
//      QList<QVariant> &list)
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDesignerWidgetDataBaseItemInterface24setDefaultPropertyValuesERK5QListI8QVariantE(
    QDesignerWidgetDataBaseItemInterface *self,
    const QList<QVariant> *list) {
  self->setDefaultPropertyValues(*list);
}

//  QList<QVariant>
//      QDesignerWidgetDataBaseItemInterface::defaultPropertyValues() const
extern "C" Q_DECL_EXPORT
QList<QVariant> *ritual_ZNK36QDesignerWidgetDataBaseItemInterface21defaultPropertyValuesEv(
    const QDesignerWidgetDataBaseItemInterface *self) {
  return new QList<QVariant>(self->defaultPropertyValues());
}

//  a Python function taken by a CuteQDesignerWidgetDataBaseItemInterface,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDesignerWidgetDataBaseItemInterface(
    QDesignerWidgetDataBaseItemInterface *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDesignerWidgetDataBaseItemInterface *>(self)->take(key, call);
}

//  QList<QDesignerWidgetDataBaseItemInterface *>::QList()
extern "C" Q_DECL_EXPORT
QList<QDesignerWidgetDataBaseItemInterface *> *ritual_list_make_QDesignerWidgetDataBaseItemInterface_ptr() {
  return new QList<QDesignerWidgetDataBaseItemInterface *>();
}

//  void QList<QDesignerWidgetDataBaseItemInterface *>::append(const
//      QDesignerWidgetDataBaseItemInterface * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QDesignerWidgetDataBaseItemInterface_ptr(
    QList<QDesignerWidgetDataBaseItemInterface *> *self,
    QDesignerWidgetDataBaseItemInterface *element) {
  self->append(element);
}

//  qsizetype QList<QDesignerWidgetDataBaseItemInterface *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QDesignerWidgetDataBaseItemInterface_ptr(
    const QList<QDesignerWidgetDataBaseItemInterface *> *self) {
  return self->size();
}

//  const QDesignerWidgetDataBaseItemInterface *
//      &QList<QDesignerWidgetDataBaseItemInterface *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QDesignerWidgetDataBaseItemInterface *ritual_list_at_QDesignerWidgetDataBaseItemInterface_ptr(
    const QList<QDesignerWidgetDataBaseItemInterface *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QDesignerWidgetDataBaseItemInterface *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QDesignerWidgetDataBaseItemInterface_ptr(
    QList<QDesignerWidgetDataBaseItemInterface *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QDesignerWidgetDataBaseItemInterface::QDesignerWidgetDataBaseItemInterfac
//      e()
extern "C" Q_DECL_EXPORT
QDesignerWidgetDataBaseItemInterface *ritual_ZN36QDesignerWidgetDataBaseItemInterfaceC1Ev() {
  return new CuteQDesignerWidgetDataBaseItemInterface();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QDesignerWidgetDataBaseItemInterface, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDesignerWidgetDataBaseItemInterface() {
  return new QMetaType(QMetaType::fromType<QDesignerWidgetDataBaseItemInterface>());
}

//  the QMetaType of QList<QDesignerWidgetDataBaseItemInterface *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QDesignerWidgetDataBaseItemInterface_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QDesignerWidgetDataBaseItemInterface *>>());
}

//  the QMetaSequence of QList<QDesignerWidgetDataBaseItemInterface *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QDesignerWidgetDataBaseItemInterface_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QDesignerWidgetDataBaseItemInterface *>>());
}
