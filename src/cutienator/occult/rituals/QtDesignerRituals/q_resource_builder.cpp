//  Written by hand on 2026-12-21 (his order of 2026-12-14): the rituals of
//  QResourceBuilder, a class of Qt Designer's private header
//  'resourcebuilder_p.h', Qt 6.12.0, which a program can make, and which
//  QAbstractFormBuilder's 'resourceBuilder' hands out and
//  'setResourceBuilder' takes; kept by hand, see
//  bin/dev_tooling/by_hand.txt.
#include <QtDesigner/private/resourcebuilder_p.h>
#include <QtCore/qdir.h>
#include <QtCore/qlist.h>
#include <QtCore/qmetatype.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qvariant.h>
#include <cstring>

//  A QResourceBuilder that Python can take functions over in. Every
//  QResourceBuilder Python makes is one. Each function below asks the
//  Python function handed over for it, and runs Qt's own without one.
typedef const QVariant * (*CuteQResourceBuilderCall0)(
    const void *, const QDir *, const DomProperty *, int *);
typedef const QVariant * (*CuteQResourceBuilderCall1)(
    const void *, const QVariant *, int *);
typedef void * (*CuteQResourceBuilderCall2)(
    const void *, const QDir *, const QVariant *, int *);
typedef bool (*CuteQResourceBuilderCall3)(
    const void *, const DomProperty *, int *);
typedef bool (*CuteQResourceBuilderCall4)(
    const void *, const QVariant *, int *);
class CuteQResourceBuilder : public QResourceBuilder {
public:
  using QResourceBuilder::QResourceBuilder;
  CuteQResourceBuilder(const QResourceBuilder &other)
      : QResourceBuilder(other) {}
  void *taken[5] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(
            key, "_ZNK16QResourceBuilder12loadResourceERK4QDirPK11DomProperty")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QResourceBuilder13toNativeValueERK8QVariant")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(
            key, "_ZNK16QResourceBuilder12saveResourceERK4QDirRK8QVariant")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(
            key, "_ZNK16QResourceBuilder18isResourcePropertyEPK11DomProperty")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QResourceBuilder14isResourceTypeERK8QVariant")) {
      taken[4] = call;
      return true;
    }
    return false;
  }

  //  QVariant QResourceBuilder::loadResource(const QDir &workingDirectory,
  //      const DomProperty *property) const
  QVariant loadResource(
      const QDir &workingDirectory,
      const DomProperty *property) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQResourceBuilderCall0 cuteCall =
          reinterpret_cast<CuteQResourceBuilderCall0>(taken[0]);
      const QVariant *cuteGiven =
          cuteCall(this, &workingDirectory, property, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QResourceBuilder::loadResource(workingDirectory, property);
  }

  //  QVariant QResourceBuilder::toNativeValue(const QVariant &value) const
  QVariant toNativeValue(const QVariant &value) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQResourceBuilderCall1 cuteCall =
          reinterpret_cast<CuteQResourceBuilderCall1>(taken[1]);
      const QVariant *cuteGiven = cuteCall(this, &value, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QResourceBuilder::toNativeValue(value);
  }

  //  DomProperty *QResourceBuilder::saveResource(const QDir
  //      &workingDirectory, const QVariant &value) const
  DomProperty *saveResource(
      const QDir &workingDirectory,
      const QVariant &value) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQResourceBuilderCall2 cuteCall =
          reinterpret_cast<CuteQResourceBuilderCall2>(taken[2]);
      void *cuteGiven =
          cuteCall(this, &workingDirectory, &value, &cuteHandled);
      if (cuteHandled) return static_cast<DomProperty *>(cuteGiven);
    }
    return QResourceBuilder::saveResource(workingDirectory, value);
  }

  //  bool QResourceBuilder::isResourceProperty(const DomProperty *p) const
  bool isResourceProperty(const DomProperty *p) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQResourceBuilderCall3 cuteCall =
          reinterpret_cast<CuteQResourceBuilderCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, p, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QResourceBuilder::isResourceProperty(p);
  }

  //  bool QResourceBuilder::isResourceType(const QVariant &value) const
  bool isResourceType(const QVariant &value) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQResourceBuilderCall4 cuteCall =
          reinterpret_cast<CuteQResourceBuilderCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, &value, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QResourceBuilder::isResourceType(value);
  }
};

//  QResourceBuilder::QResourceBuilder()
extern "C" Q_DECL_EXPORT
QResourceBuilder *ritual_cute_q_resource_builder_new() {
  return new CuteQResourceBuilder();
}

//  QResourceBuilder::QResourceBuilder(const QResourceBuilder &other), which
//  C++ writes itself
extern "C" Q_DECL_EXPORT
QResourceBuilder *ritual_cute_q_resource_builder_copy(
    const QResourceBuilder *other) {
  return new CuteQResourceBuilder(*other);
}

//  QResourceBuilder::~QResourceBuilder()
extern "C" Q_DECL_EXPORT
void ritual_cute_q_resource_builder_delete(QResourceBuilder *self) {
  delete self;
}

//  a Python function taken by a CuteQResourceBuilder, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_cute_q_resource_builder_take(
    QResourceBuilder *self,
    const char *key,
    void *call) {
  return static_cast<CuteQResourceBuilder *>(self)->take(key, call);
}

//  the QMetaType of QResourceBuilder, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QResourceBuilder() {
  return new QMetaType(QMetaType::fromType<QResourceBuilder>());
}

//  QVariant QResourceBuilder::loadResource(const QDir &workingDirectory,
//      const DomProperty *property) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_cute_q_resource_builder_loadResource(
    const QResourceBuilder *self,
    const QDir *workingDirectory,
    const DomProperty *property) {
  return new QVariant(self->loadResource(*workingDirectory, property));
}

//  QVariant QResourceBuilder::loadResource(const QDir &workingDirectory,
//      const DomProperty *property) const: Qt's own
extern "C" Q_DECL_EXPORT
QVariant *ritual_cute_q_resource_builder_own_loadResource(
    const QResourceBuilder *self,
    const QDir *workingDirectory,
    const DomProperty *property) {
  return new QVariant(
      self->QResourceBuilder::loadResource(*workingDirectory, property));
}

//  QVariant QResourceBuilder::toNativeValue(const QVariant &value) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_cute_q_resource_builder_toNativeValue(
    const QResourceBuilder *self,
    const QVariant *value) {
  return new QVariant(self->toNativeValue(*value));
}

//  QVariant QResourceBuilder::toNativeValue(const QVariant &value) const:
//      Qt's own
extern "C" Q_DECL_EXPORT
QVariant *ritual_cute_q_resource_builder_own_toNativeValue(
    const QResourceBuilder *self,
    const QVariant *value) {
  return new QVariant(self->QResourceBuilder::toNativeValue(*value));
}

//  DomProperty *QResourceBuilder::saveResource(const QDir
//      &workingDirectory, const QVariant &value) const
extern "C" Q_DECL_EXPORT
DomProperty *ritual_cute_q_resource_builder_saveResource(
    const QResourceBuilder *self,
    const QDir *workingDirectory,
    const QVariant *value) {
  return self->saveResource(*workingDirectory, *value);
}

//  DomProperty *QResourceBuilder::saveResource(const QDir
//      &workingDirectory, const QVariant &value) const: Qt's own
extern "C" Q_DECL_EXPORT
DomProperty *ritual_cute_q_resource_builder_own_saveResource(
    const QResourceBuilder *self,
    const QDir *workingDirectory,
    const QVariant *value) {
  return self->QResourceBuilder::saveResource(*workingDirectory, *value);
}

//  bool QResourceBuilder::isResourceProperty(const DomProperty *p) const
extern "C" Q_DECL_EXPORT
bool ritual_cute_q_resource_builder_isResourceProperty(
    const QResourceBuilder *self,
    const DomProperty *p) {
  return self->isResourceProperty(p);
}

//  bool QResourceBuilder::isResourceProperty(const DomProperty *p) const:
//      Qt's own
extern "C" Q_DECL_EXPORT
bool ritual_cute_q_resource_builder_own_isResourceProperty(
    const QResourceBuilder *self,
    const DomProperty *p) {
  return self->QResourceBuilder::isResourceProperty(p);
}

//  bool QResourceBuilder::isResourceType(const QVariant &value) const
extern "C" Q_DECL_EXPORT
bool ritual_cute_q_resource_builder_isResourceType(
    const QResourceBuilder *self,
    const QVariant *value) {
  return self->isResourceType(*value);
}

//  bool QResourceBuilder::isResourceType(const QVariant &value) const: Qt's
//      own
extern "C" Q_DECL_EXPORT
bool ritual_cute_q_resource_builder_own_isResourceType(
    const QResourceBuilder *self,
    const QVariant *value) {
  return self->QResourceBuilder::isResourceType(*value);
}

//  const QStringList &QResourceBuilder::themeIconNames(): a copy
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_cute_q_resource_builder_themeIconNames() {
  return new QList<QString>(QResourceBuilder::themeIconNames());
}

//  int QResourceBuilder::themeIconIndex(QStringView name)
extern "C" Q_DECL_EXPORT
int ritual_cute_q_resource_builder_themeIconIndex(const QString *name) {
  return QResourceBuilder::themeIconIndex(QStringView(*name));
}

//  QString QResourceBuilder::fullyQualifiedThemeIconName(int i)
extern "C" Q_DECL_EXPORT
QString *ritual_cute_q_resource_builder_fullyQualifiedThemeIconName(int i) {
  return new QString(QResourceBuilder::fullyQualifiedThemeIconName(i));
}

//  int QResourceBuilder::iconStateFlags(const DomResourceIcon *resIcon)
extern "C" Q_DECL_EXPORT
int ritual_cute_q_resource_builder_iconStateFlags(
    const DomResourceIcon *resIcon) {
  return QResourceBuilder::iconStateFlags(resIcon);
}
