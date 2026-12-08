//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qplugin.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qplugin.h>
#include <QtCore/qjsonobject.h>
#include <QtCore/qlist.h>
#include <QtCore/qmetatype.h>

//  QStaticPlugin::QStaticPlugin(QtPluginInstanceFunction i,
//      QtPluginMetaDataFunction m)
extern "C" Q_DECL_EXPORT
QStaticPlugin *ritual_ZN13QStaticPluginC1EPFP7QObjectvEPF15QPluginMetaDatavE(
    void *i,
    void *m) {
  return new QStaticPlugin(
      reinterpret_cast<QtPluginInstanceFunction>(i),
      reinterpret_cast<QtPluginMetaDataFunction>(m));
}

//  QJsonObject QStaticPlugin::metaData() const
extern "C" Q_DECL_EXPORT
QJsonObject *ritual_ZNK13QStaticPlugin8metaDataEv(
    const QStaticPlugin *self) {
  return new QJsonObject(self->metaData());
}

//  QStaticPlugin::QStaticPlugin(const QStaticPlugin &other)
extern "C" Q_DECL_EXPORT
QStaticPlugin *ritual_ZN13QStaticPluginC1ERKS_(const QStaticPlugin *other) {
  return new QStaticPlugin(*other);
}

//  QStaticPlugin::~QStaticPlugin()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStaticPluginD1Ev(QStaticPlugin *self) {
  delete self;
}

//  reads the data member QtPluginInstanceFunction QStaticPlugin::instance
extern "C" Q_DECL_EXPORT
void *ritual_get_13QStaticPlugin8instance(QStaticPlugin *self) {
  return reinterpret_cast<void *>(self->instance);
}

//  writes the data member QtPluginInstanceFunction QStaticPlugin::instance
extern "C" Q_DECL_EXPORT
void ritual_set_13QStaticPlugin8instance(QStaticPlugin *self, void *value) {
  self->instance = reinterpret_cast<QtPluginInstanceFunction>(value);
}

//  the QMetaType of QStaticPlugin, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStaticPlugin() {
  return new QMetaType(QMetaType::fromType<QStaticPlugin>());
}

//  QList<QStaticPlugin>::QList()
extern "C" Q_DECL_EXPORT
QList<QStaticPlugin> *ritual_list_make_QStaticPlugin() {
  return new QList<QStaticPlugin>();
}

//  void QList<QStaticPlugin>::append(const QStaticPlugin &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QStaticPlugin(
    QList<QStaticPlugin> *self,
    const QStaticPlugin *element) {
  self->append(*element);
}

//  qsizetype QList<QStaticPlugin>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QStaticPlugin(const QList<QStaticPlugin> *self) {
  return self->size();
}

//  const QStaticPlugin &QList<QStaticPlugin>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QStaticPlugin *ritual_list_at_QStaticPlugin(
    const QList<QStaticPlugin> *self,
    long long index) {
  return new QStaticPlugin(self->at(index));
}

//  QList<QStaticPlugin>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QStaticPlugin(QList<QStaticPlugin> *self) {
  delete self;
}

//  the QMetaType of QList<QStaticPlugin>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QStaticPlugin() {
  return new QMetaType(QMetaType::fromType<QList<QStaticPlugin>>());
}

//  the QMetaSequence of QList<QStaticPlugin>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QStaticPlugin() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QStaticPlugin>>());
}
