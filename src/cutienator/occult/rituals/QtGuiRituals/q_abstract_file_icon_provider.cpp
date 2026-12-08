//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qabstractfileiconprovider.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qabstractfileiconprovider.h>
#include <QtGui/qicon.h>
#include <QtCore/qfileinfo.h>
#include <QtCore/qstring.h>
#include <cstring>
#include <QtCore/qmetatype.h>

//  A QAbstractFileIconProvider that Python can take functions over in. Every QAbstractFileIconProvider
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QIcon * (*CuteQAbstractFileIconProviderCall0)(const void *, int, int *);
typedef const QIcon * (*CuteQAbstractFileIconProviderCall1)(const void *, const QFileInfo *, int *);
typedef QString * (*CuteQAbstractFileIconProviderCall2)(const void *, const QFileInfo *, int *);
typedef void (*CuteQAbstractFileIconProviderCall3)(const void *, int, int *);
typedef int (*CuteQAbstractFileIconProviderCall4)(const void *, int *);
class CuteQAbstractFileIconProvider : public QAbstractFileIconProvider {
public:
  using QAbstractFileIconProvider::QAbstractFileIconProvider;
  void *taken[5] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK25QAbstractFileIconProvider4iconENS_8IconTypeE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK25QAbstractFileIconProvider4iconERK9QFileInfo")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK25QAbstractFileIconProvider4typeERK9QFileInfo")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN25QAbstractFileIconProvider10setOptionsE6QFlagsINS_6OptionEE")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK25QAbstractFileIconProvider7optionsEv")) {
      taken[4] = call;
      return true;
    }
    return false;
  }

  //  QIcon QAbstractFileIconProvider::icon(IconType a0) const
  QIcon icon(QAbstractFileIconProvider::IconType a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQAbstractFileIconProviderCall0 cuteCall = reinterpret_cast<CuteQAbstractFileIconProviderCall0>(taken[0]);
      const QIcon * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractFileIconProvider::icon(a0);
  }

  //  QIcon QAbstractFileIconProvider::icon(const QFileInfo &a0) const
  QIcon icon(const QFileInfo &a0) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQAbstractFileIconProviderCall1 cuteCall = reinterpret_cast<CuteQAbstractFileIconProviderCall1>(taken[1]);
      const QIcon * cuteGiven = cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractFileIconProvider::icon(a0);
  }

  //  QString QAbstractFileIconProvider::type(const QFileInfo &a0) const
  QString type(const QFileInfo &a0) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQAbstractFileIconProviderCall2 cuteCall = reinterpret_cast<CuteQAbstractFileIconProviderCall2>(taken[2]);
      QString * cuteGiven = cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QAbstractFileIconProvider::type(a0);
  }

  //  void QAbstractFileIconProvider::setOptions(Options a0)
  void setOptions(QAbstractFileIconProvider::Options a0) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQAbstractFileIconProviderCall3 cuteCall = reinterpret_cast<CuteQAbstractFileIconProviderCall3>(taken[3]);
      cuteCall(this, static_cast<int>(a0.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractFileIconProvider::setOptions(a0);
  }

  //  Options QAbstractFileIconProvider::options() const
  QAbstractFileIconProvider::Options options() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQAbstractFileIconProviderCall4 cuteCall = reinterpret_cast<CuteQAbstractFileIconProviderCall4>(taken[4]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<QAbstractFileIconProvider::Option>::fromInt(cuteGiven);
    }
    return QAbstractFileIconProvider::options();
  }
};

//  QAbstractFileIconProvider::QAbstractFileIconProvider()
extern "C" Q_DECL_EXPORT
QAbstractFileIconProvider *ritual_ZN25QAbstractFileIconProviderC1Ev() {
  return new CuteQAbstractFileIconProvider();
}

//  QAbstractFileIconProvider::~QAbstractFileIconProvider()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QAbstractFileIconProviderD1Ev(
    QAbstractFileIconProvider *self) {
  delete self;
}

//  QIcon QAbstractFileIconProvider::icon(IconType a0) const
extern "C" Q_DECL_EXPORT
QIcon *ritual_ZNK25QAbstractFileIconProvider4iconENS_8IconTypeE(
    const QAbstractFileIconProvider *self,
    QAbstractFileIconProvider::IconType a0) {
  return new QIcon(self->icon(a0));
}

//  QIcon QAbstractFileIconProvider::icon(const QFileInfo &a0) const
extern "C" Q_DECL_EXPORT
QIcon *ritual_ZNK25QAbstractFileIconProvider4iconERK9QFileInfo(
    const QAbstractFileIconProvider *self,
    const QFileInfo *a0) {
  return new QIcon(self->icon(*a0));
}

//  QString QAbstractFileIconProvider::type(const QFileInfo &a0) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK25QAbstractFileIconProvider4typeERK9QFileInfo(
    const QAbstractFileIconProvider *self,
    const QFileInfo *a0) {
  return new QString(self->type(*a0));
}

//  void QAbstractFileIconProvider::setOptions(Options a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QAbstractFileIconProvider10setOptionsE6QFlagsINS_6OptionEE(
    QAbstractFileIconProvider *self,
    int a0) {
  self->setOptions(QFlags<QAbstractFileIconProvider::Option>::fromInt(a0));
}

//  Options QAbstractFileIconProvider::options() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK25QAbstractFileIconProvider7optionsEv(
    const QAbstractFileIconProvider *self) {
  return static_cast<int>(self->options().toInt());
}

//  a Python function taken by a CuteQAbstractFileIconProvider, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAbstractFileIconProvider(
    QAbstractFileIconProvider *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAbstractFileIconProvider *>(self)->take(key, call);
}

//  the QMetaType of QAbstractFileIconProvider, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAbstractFileIconProvider() {
  return new QMetaType(QMetaType::fromType<QAbstractFileIconProvider>());
}

//  the meta-object moc wrote for QAbstractFileIconProvider, which Qt marks
//      Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QAbstractFileIconProvider() {
  return &QAbstractFileIconProvider::staticMetaObject;
}

//  QIcon QAbstractFileIconProvider::icon(IconType a0) const
extern "C" Q_DECL_EXPORT
QIcon *ritual_own_ZNK25QAbstractFileIconProvider4iconENS_8IconTypeE(
    const QAbstractFileIconProvider *self,
    QAbstractFileIconProvider::IconType a0) {
  return new QIcon(self->QAbstractFileIconProvider::icon(a0));
}

//  QIcon QAbstractFileIconProvider::icon(const QFileInfo &a0) const
extern "C" Q_DECL_EXPORT
QIcon *ritual_own_ZNK25QAbstractFileIconProvider4iconERK9QFileInfo(
    const QAbstractFileIconProvider *self,
    const QFileInfo *a0) {
  return new QIcon(self->QAbstractFileIconProvider::icon(*a0));
}

//  QString QAbstractFileIconProvider::type(const QFileInfo &a0) const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK25QAbstractFileIconProvider4typeERK9QFileInfo(
    const QAbstractFileIconProvider *self,
    const QFileInfo *a0) {
  return new QString(self->QAbstractFileIconProvider::type(*a0));
}

//  void QAbstractFileIconProvider::setOptions(Options a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN25QAbstractFileIconProvider10setOptionsE6QFlagsINS_6OptionEE(
    QAbstractFileIconProvider *self,
    int a0) {
  self->QAbstractFileIconProvider::setOptions(
      QFlags<QAbstractFileIconProvider::Option>::fromInt(a0));
}

//  Options QAbstractFileIconProvider::options() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK25QAbstractFileIconProvider7optionsEv(
    const QAbstractFileIconProvider *self) {
  return static_cast<int>(
      self->QAbstractFileIconProvider::options().toInt());
}
