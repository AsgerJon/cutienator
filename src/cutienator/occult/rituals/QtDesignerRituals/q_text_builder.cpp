//  Written by hand on 2026-12-21 (his order of 2026-12-14): the rituals of
//  QTextBuilder, a class of Qt Designer's private header 'textbuilder_p.h',
//  Qt 6.12.0, which a program can make, and which QAbstractFormBuilder's
//  'textBuilder' hands out and 'setTextBuilder' takes; kept by hand, see
//  bin/dev_tooling/by_hand.txt.
#include <QtDesigner/private/textbuilder_p.h>
#include <QtCore/qmetatype.h>
#include <QtCore/qvariant.h>
#include <cstring>

//  A QTextBuilder that Python can take functions over in. Every
//  QTextBuilder Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QVariant * (*CuteQTextBuilderCall0)(
    const void *, const DomProperty *, int *);
typedef const QVariant * (*CuteQTextBuilderCall1)(
    const void *, const QVariant *, int *);
typedef void * (*CuteQTextBuilderCall2)(
    const void *, const QVariant *, int *);
class CuteQTextBuilder : public QTextBuilder {
public:
  using QTextBuilder::QTextBuilder;
  CuteQTextBuilder(const QTextBuilder &other) : QTextBuilder(other) {}
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK12QTextBuilder8loadTextEPK11DomProperty")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QTextBuilder13toNativeValueERK8QVariant")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QTextBuilder8saveTextERK8QVariant")) {
      taken[2] = call;
      return true;
    }
    return false;
  }

  //  QVariant QTextBuilder::loadText(const DomProperty *property) const
  QVariant loadText(const DomProperty *property) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQTextBuilderCall0 cuteCall =
          reinterpret_cast<CuteQTextBuilderCall0>(taken[0]);
      const QVariant *cuteGiven = cuteCall(this, property, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QTextBuilder::loadText(property);
  }

  //  QVariant QTextBuilder::toNativeValue(const QVariant &value) const
  QVariant toNativeValue(const QVariant &value) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQTextBuilderCall1 cuteCall =
          reinterpret_cast<CuteQTextBuilderCall1>(taken[1]);
      const QVariant *cuteGiven = cuteCall(this, &value, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QTextBuilder::toNativeValue(value);
  }

  //  DomProperty *QTextBuilder::saveText(const QVariant &value) const
  DomProperty *saveText(const QVariant &value) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQTextBuilderCall2 cuteCall =
          reinterpret_cast<CuteQTextBuilderCall2>(taken[2]);
      void *cuteGiven = cuteCall(this, &value, &cuteHandled);
      if (cuteHandled) return static_cast<DomProperty *>(cuteGiven);
    }
    return QTextBuilder::saveText(value);
  }
};

//  QTextBuilder::QTextBuilder()
extern "C" Q_DECL_EXPORT
QTextBuilder *ritual_cute_q_text_builder_new() {
  return new CuteQTextBuilder();
}

//  QTextBuilder::QTextBuilder(const QTextBuilder &other), which C++ writes
//  itself
extern "C" Q_DECL_EXPORT
QTextBuilder *ritual_cute_q_text_builder_copy(const QTextBuilder *other) {
  return new CuteQTextBuilder(*other);
}

//  QTextBuilder::~QTextBuilder()
extern "C" Q_DECL_EXPORT
void ritual_cute_q_text_builder_delete(QTextBuilder *self) {
  delete self;
}

//  a Python function taken by a CuteQTextBuilder, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_cute_q_text_builder_take(
    QTextBuilder *self,
    const char *key,
    void *call) {
  return static_cast<CuteQTextBuilder *>(self)->take(key, call);
}

//  the QMetaType of QTextBuilder, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextBuilder() {
  return new QMetaType(QMetaType::fromType<QTextBuilder>());
}

//  QVariant QTextBuilder::loadText(const DomProperty *property) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_cute_q_text_builder_loadText(
    const QTextBuilder *self,
    const DomProperty *property) {
  return new QVariant(self->loadText(property));
}

//  QVariant QTextBuilder::loadText(const DomProperty *property) const: Qt's
//      own
extern "C" Q_DECL_EXPORT
QVariant *ritual_cute_q_text_builder_own_loadText(
    const QTextBuilder *self,
    const DomProperty *property) {
  return new QVariant(self->QTextBuilder::loadText(property));
}

//  QVariant QTextBuilder::toNativeValue(const QVariant &value) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_cute_q_text_builder_toNativeValue(
    const QTextBuilder *self,
    const QVariant *value) {
  return new QVariant(self->toNativeValue(*value));
}

//  QVariant QTextBuilder::toNativeValue(const QVariant &value) const: Qt's
//      own
extern "C" Q_DECL_EXPORT
QVariant *ritual_cute_q_text_builder_own_toNativeValue(
    const QTextBuilder *self,
    const QVariant *value) {
  return new QVariant(self->QTextBuilder::toNativeValue(*value));
}

//  DomProperty *QTextBuilder::saveText(const QVariant &value) const
extern "C" Q_DECL_EXPORT
DomProperty *ritual_cute_q_text_builder_saveText(
    const QTextBuilder *self,
    const QVariant *value) {
  return self->saveText(*value);
}

//  DomProperty *QTextBuilder::saveText(const QVariant &value) const: Qt's
//      own
extern "C" Q_DECL_EXPORT
DomProperty *ritual_cute_q_text_builder_own_saveText(
    const QTextBuilder *self,
    const QVariant *value) {
  return self->QTextBuilder::saveText(*value);
}
