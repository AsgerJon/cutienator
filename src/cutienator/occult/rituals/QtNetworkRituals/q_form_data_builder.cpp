//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/qformdatabuilder.h, Qt 6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-13 (the ledger's P5): buildMultiPart hands
//  over the QHttpMultiPart itself, taken out of the std::unique_ptr, as
//  RitualGenerator's SmartPointerExpert writes it now; the cute class
//  takes the object, not the pointer that held it.
#include <QtNetwork/qtnetworkglobal.h>
#if (defined(Q_OS_WASM)) || (QT_CONFIG(http))
#if QT_CONFIG(http)
#include <QtNetwork/qformdatabuilder.h>
#include <QtCore/qanystringview.h>
#include <QtCore/qstring.h>
#include <memory>
#include <QtNetwork/QHttpMultiPart>
#include <QtCore/QFlags>
#include <QtNetwork/QFormDataBuilder>

//  QFormDataBuilder::QFormDataBuilder()
extern "C" Q_DECL_EXPORT
QFormDataBuilder *ritual_ZN16QFormDataBuilderC1Ev() {
  return new QFormDataBuilder();
}

//  QFormDataBuilder::QFormDataBuilder(QFormDataBuilder &&other)
extern "C" Q_DECL_EXPORT
QFormDataBuilder *ritual_ZN16QFormDataBuilderC1EOS_(
    QFormDataBuilder *other) {
  return new QFormDataBuilder(std::move(*other));
}

//  QFormDataBuilder &QFormDataBuilder::operator=(QFormDataBuilder &&other)
extern "C" Q_DECL_EXPORT
QFormDataBuilder *ritual_ZN16QFormDataBuilderaSEOS_(
    QFormDataBuilder *self,
    QFormDataBuilder *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QFormDataBuilder::swap(QFormDataBuilder &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QFormDataBuilder4swapERS_(
    QFormDataBuilder *self,
    QFormDataBuilder *other) {
  self->swap(*other);
}

//  QFormDataBuilder::~QFormDataBuilder()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QFormDataBuilderD1Ev(QFormDataBuilder *self) {
  delete self;
}

//  QFormDataPartBuilder QFormDataBuilder::part(QAnyStringView name)
extern "C" Q_DECL_EXPORT
QFormDataPartBuilder *ritual_ZN16QFormDataBuilder4partE14QAnyStringView(
    QFormDataBuilder *self,
    const QString *name) {
  return new QFormDataPartBuilder(self->part(QAnyStringView(*name)));
}

//  std::unique_ptr<QHttpMultiPart> QFormDataBuilder::buildMultiPart(Options
//      options)
extern "C" Q_DECL_EXPORT
QHttpMultiPart *ritual_ZN16QFormDataBuilder14buildMultiPartE6QFlagsINS_6OptionEE(
    QFormDataBuilder *self,
    int options) {
  return (self->buildMultiPart(
      QFlags<QFormDataBuilder::Option>::fromInt(options))).release();
}



//  a std::unique_ptr<QHttpMultiPart> a ritual of QFormDataBuilder gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QFormDataBuilder__std_unique_ptr_QHttpMultiPart(
    std::unique_ptr<QHttpMultiPart> *self) {
  delete self;
}

#endif  // QT_CONFIG(http)
#endif  // (defined(Q_OS_WASM)) || (QT_CONFIG(http))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (defined(Q_OS_WASM)) || (QT_CONFIG(http))
#if QT_CONFIG(http)



#endif  // QT_CONFIG(http)
#endif  // (defined(Q_OS_WASM)) || (QT_CONFIG(http))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (defined(Q_OS_WASM)) || (QT_CONFIG(http))
#if QT_CONFIG(http)

//  the QMetaType of QFormDataBuilder, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFormDataBuilder() {
  return new QMetaType(QMetaType::fromType<QFormDataBuilder>());
}

#endif  // QT_CONFIG(http)
#endif  // (defined(Q_OS_WASM)) || (QT_CONFIG(http))
