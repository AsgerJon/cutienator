//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qfileiconprovider.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qfileiconprovider.h>
#include <QtGui/qicon.h>
#include <QtCore/qfileinfo.h>
#include <QtCore/qstring.h>
#include <cstring>
#include <QtCore/qmetatype.h>

//  A QFileIconProvider that Python can take functions over in. Every QFileIconProvider
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QIcon * (*CuteQFileIconProviderCall0)(const void *, int, int *);
typedef const QIcon * (*CuteQFileIconProviderCall1)(const void *, const QFileInfo *, int *);
typedef QString * (*CuteQFileIconProviderCall2)(const void *, const QFileInfo *, int *);
typedef void (*CuteQFileIconProviderCall3)(const void *, int, int *);
typedef int (*CuteQFileIconProviderCall4)(const void *, int *);
class CuteQFileIconProvider : public QFileIconProvider {
public:
  using QFileIconProvider::QFileIconProvider;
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

  //  QIcon QFileIconProvider::icon(IconType type) const
  QIcon icon(QAbstractFileIconProvider::IconType type) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQFileIconProviderCall0 cuteCall = reinterpret_cast<CuteQFileIconProviderCall0>(taken[0]);
      const QIcon * cuteGiven = cuteCall(this, static_cast<int>(type), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFileIconProvider::icon(type);
  }

  //  QIcon QFileIconProvider::icon(const QFileInfo &info) const
  QIcon icon(const QFileInfo &info) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQFileIconProviderCall1 cuteCall = reinterpret_cast<CuteQFileIconProviderCall1>(taken[1]);
      const QIcon * cuteGiven = cuteCall(this, &info, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFileIconProvider::icon(info);
  }

  //  QString QAbstractFileIconProvider::type(const QFileInfo &a0) const
  QString type(const QFileInfo &a0) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQFileIconProviderCall2 cuteCall = reinterpret_cast<CuteQFileIconProviderCall2>(taken[2]);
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
      CuteQFileIconProviderCall3 cuteCall = reinterpret_cast<CuteQFileIconProviderCall3>(taken[3]);
      cuteCall(this, static_cast<int>(a0.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractFileIconProvider::setOptions(a0);
  }

  //  Options QAbstractFileIconProvider::options() const
  QAbstractFileIconProvider::Options options() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQFileIconProviderCall4 cuteCall = reinterpret_cast<CuteQFileIconProviderCall4>(taken[4]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<QAbstractFileIconProvider::Option>::fromInt(cuteGiven);
    }
    return QAbstractFileIconProvider::options();
  }
};

//  QFileIconProvider::QFileIconProvider()
extern "C" Q_DECL_EXPORT
QFileIconProvider *ritual_ZN17QFileIconProviderC1Ev() {
  return new CuteQFileIconProvider();
}

//  QFileIconProvider::~QFileIconProvider()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QFileIconProviderD1Ev(QFileIconProvider *self) {
  delete self;
}

//  QIcon QFileIconProvider::icon(IconType type) const
extern "C" Q_DECL_EXPORT
QIcon *ritual_ZNK17QFileIconProvider4iconEN25QAbstractFileIconProvider8IconTypeE(
    const QFileIconProvider *self,
    QAbstractFileIconProvider::IconType type) {
  return new QIcon(self->icon(type));
}

//  QIcon QFileIconProvider::icon(const QFileInfo &info) const
extern "C" Q_DECL_EXPORT
QIcon *ritual_ZNK17QFileIconProvider4iconERK9QFileInfo(
    const QFileIconProvider *self,
    const QFileInfo *info) {
  return new QIcon(self->icon(*info));
}

//  a Python function taken by a CuteQFileIconProvider, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QFileIconProvider(
    QFileIconProvider *self,
    const char *key,
    void *call) {
  return static_cast<CuteQFileIconProvider *>(self)->take(key, call);
}

//  the QMetaType of QFileIconProvider, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFileIconProvider() {
  return new QMetaType(QMetaType::fromType<QFileIconProvider>());
}

//  QIcon QFileIconProvider::icon(IconType type) const
extern "C" Q_DECL_EXPORT
QIcon *ritual_own_ZNK17QFileIconProvider4iconEN25QAbstractFileIconProvider8IconTypeE(
    const QFileIconProvider *self,
    QAbstractFileIconProvider::IconType type) {
  return new QIcon(self->QFileIconProvider::icon(type));
}

//  QIcon QFileIconProvider::icon(const QFileInfo &info) const
extern "C" Q_DECL_EXPORT
QIcon *ritual_own_ZNK17QFileIconProvider4iconERK9QFileInfo(
    const QFileIconProvider *self,
    const QFileInfo *info) {
  return new QIcon(self->QFileIconProvider::icon(*info));
}
