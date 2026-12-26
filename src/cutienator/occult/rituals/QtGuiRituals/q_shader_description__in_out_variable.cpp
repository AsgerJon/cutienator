//  Written by hand on 2026-12-14, on his order of that day: the rituals of
//  QShaderDescription::InOutVariable, a struct Qt writes inside
//  QShaderDescription: one input or output of a shader, or one sampler or
//  image it reads: its name, its type, and the location or the binding it is
//  at. Qt declares it in 'rhi/qshaderdescription.h' and gives its objects in
//  'QShaderDescription::inputVariables', 'outputVariables',
//  'combinedImageSamplers', 'separateImages', 'separateSamplers' and
//  'storageImages'. It has data members alone, each read and written by
//  rituals of its own; a member that is a class of Qt is read in place. The
//  last five are those of 'QList<QShaderDescription::InOutVariable>', the
//  list of them. The dev tooling writes no ritual file for a class of that
//  folder.
//  Edited by hand on 2026-12-26 (the ledger's P343): 'ritual_meta_type_'.
#include <QtGui/rhi/qshaderdescription.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>
#include <QtCore/qmetacontainer.h>
#include <QtCore/qmetatype.h>
#include <QtCore/qdebug.h>

//  QShaderDescription::InOutVariable::InOutVariable(), which the compiler
//      writes: every data member as Qt's declaration sets it
extern "C" Q_DECL_EXPORT
QShaderDescription::InOutVariable *ritual_cute_shader_in_out_var_new() {
  return new QShaderDescription::InOutVariable();
}

//  QShaderDescription::InOutVariable::InOutVariable(const
//      QShaderDescription::InOutVariable &other), which the compiler writes
extern "C" Q_DECL_EXPORT
QShaderDescription::InOutVariable *ritual_cute_shader_in_out_var_copy(
    const QShaderDescription::InOutVariable *other) {
  return new QShaderDescription::InOutVariable(*other);
}

//  QShaderDescription::InOutVariable::~InOutVariable(), which the compiler
//      writes
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_in_out_var_drop(
    QShaderDescription::InOutVariable *self) {
  delete self;
}

//  reads the data member QByteArray QShaderDescription::InOutVariable::name
//  Gives the address of the member itself, inside the struct.
extern "C" Q_DECL_EXPORT
QByteArray *ritual_cute_shader_in_out_var_name(
    QShaderDescription::InOutVariable *self) {
  return &self->name;
}

//  writes the data member QByteArray QShaderDescription::InOutVariable::name
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_in_out_var_set_name(
    QShaderDescription::InOutVariable *self,
    const QByteArray *value) {
  self->name = *value;
}

//  reads the data member VariableType
//      QShaderDescription::InOutVariable::type
extern "C" Q_DECL_EXPORT
int ritual_cute_shader_in_out_var_type(
    const QShaderDescription::InOutVariable *self) {
  return static_cast<int>(self->type);
}

//  writes the data member VariableType
//      QShaderDescription::InOutVariable::type
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_in_out_var_set_type(
    QShaderDescription::InOutVariable *self,
    int value) {
  self->type = static_cast<QShaderDescription::VariableType>(value);
}

//  reads the data member int QShaderDescription::InOutVariable::location
extern "C" Q_DECL_EXPORT
int ritual_cute_shader_in_out_var_location(
    const QShaderDescription::InOutVariable *self) {
  return self->location;
}

//  writes the data member int QShaderDescription::InOutVariable::location
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_in_out_var_set_location(
    QShaderDescription::InOutVariable *self,
    int value) {
  self->location = value;
}

//  reads the data member int QShaderDescription::InOutVariable::binding
extern "C" Q_DECL_EXPORT
int ritual_cute_shader_in_out_var_binding(
    const QShaderDescription::InOutVariable *self) {
  return self->binding;
}

//  writes the data member int QShaderDescription::InOutVariable::binding
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_in_out_var_set_binding(
    QShaderDescription::InOutVariable *self,
    int value) {
  self->binding = value;
}

//  reads the data member int
//      QShaderDescription::InOutVariable::descriptorSet
extern "C" Q_DECL_EXPORT
int ritual_cute_shader_in_out_var_descriptor_set(
    const QShaderDescription::InOutVariable *self) {
  return self->descriptorSet;
}

//  writes the data member int
//      QShaderDescription::InOutVariable::descriptorSet
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_in_out_var_set_descriptor_set(
    QShaderDescription::InOutVariable *self,
    int value) {
  self->descriptorSet = value;
}

//  reads the data member ImageFormat
//      QShaderDescription::InOutVariable::imageFormat
extern "C" Q_DECL_EXPORT
int ritual_cute_shader_in_out_var_image_format(
    const QShaderDescription::InOutVariable *self) {
  return static_cast<int>(self->imageFormat);
}

//  writes the data member ImageFormat
//      QShaderDescription::InOutVariable::imageFormat
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_in_out_var_set_image_format(
    QShaderDescription::InOutVariable *self,
    int value) {
  self->imageFormat = static_cast<QShaderDescription::ImageFormat>(value);
}

//  reads the data member ImageFlags
//      QShaderDescription::InOutVariable::imageFlags
extern "C" Q_DECL_EXPORT
int ritual_cute_shader_in_out_var_image_flags(
    const QShaderDescription::InOutVariable *self) {
  return static_cast<int>(self->imageFlags.toInt());
}

//  writes the data member ImageFlags
//      QShaderDescription::InOutVariable::imageFlags
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_in_out_var_set_image_flags(
    QShaderDescription::InOutVariable *self,
    int value) {
  self->imageFlags = QShaderDescription::ImageFlags::fromInt(value);
}

//  reads the data member QList<int>
//      QShaderDescription::InOutVariable::arrayDims
//  Gives the address of the member itself, inside the struct.
extern "C" Q_DECL_EXPORT
QList<int> *ritual_cute_shader_in_out_var_array_dims(
    QShaderDescription::InOutVariable *self) {
  return &self->arrayDims;
}

//  writes the data member QList<int>
//      QShaderDescription::InOutVariable::arrayDims
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_in_out_var_set_array_dims(
    QShaderDescription::InOutVariable *self,
    const QList<int> *value) {
  self->arrayDims = *value;
}

//  reads the data member bool QShaderDescription::InOutVariable::perPatch
extern "C" Q_DECL_EXPORT
bool ritual_cute_shader_in_out_var_per_patch(
    const QShaderDescription::InOutVariable *self) {
  return self->perPatch;
}

//  writes the data member bool QShaderDescription::InOutVariable::perPatch
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_in_out_var_set_per_patch(
    QShaderDescription::InOutVariable *self,
    bool value) {
  self->perPatch = value;
}

//  reads the data member QList<QShaderDescription::BlockVariable>
//      QShaderDescription::InOutVariable::structMembers
//  Gives the address of the member itself, inside the struct.
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::BlockVariable> *
ritual_cute_shader_in_out_var_struct_members(
    QShaderDescription::InOutVariable *self) {
  return &self->structMembers;
}

//  writes the data member QList<QShaderDescription::BlockVariable>
//      QShaderDescription::InOutVariable::structMembers
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_in_out_var_set_struct_members(
    QShaderDescription::InOutVariable *self,
    const QList<QShaderDescription::BlockVariable> *value) {
  self->structMembers = *value;
}

//  bool operator==(const QShaderDescription::InOutVariable &lhs, const
//      QShaderDescription::InOutVariable &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_cute_shader_in_out_var_equal(
    const QShaderDescription::InOutVariable *lhs,
    const QShaderDescription::InOutVariable *rhs) {
  return *lhs == *rhs;
}

//  QList<QShaderDescription::InOutVariable>::QList()
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::InOutVariable> *
ritual_cute_shader_in_out_var_list_make() {
  return new QList<QShaderDescription::InOutVariable>();
}

//  the QMetaType of QList<QShaderDescription::InOutVariable>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_cute_shader_in_out_var_list_meta_type() {
  return new QMetaType(
      QMetaType::fromType<QList<QShaderDescription::InOutVariable>>());
}

//  the QMetaSequence of QList<QShaderDescription::InOutVariable>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_cute_shader_in_out_var_list_meta_sequence() {
  return new QMetaSequence(QMetaSequence::fromContainer<
      QList<QShaderDescription::InOutVariable>>());
}

//  void QList<QShaderDescription::InOutVariable>::append(const
//      QShaderDescription::InOutVariable &value)
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_in_out_var_list_add(
    QList<QShaderDescription::InOutVariable> *self,
    const QShaderDescription::InOutVariable *element) {
  self->append(*element);
}

//  qsizetype QList<QShaderDescription::InOutVariable>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_cute_shader_in_out_var_list_size(
    const QList<QShaderDescription::InOutVariable> *self) {
  return self->size();
}

//  const QShaderDescription::InOutVariable
//      &QList<QShaderDescription::InOutVariable>::at(qsizetype i) const
//  Gives a copy, which Python owns.
extern "C" Q_DECL_EXPORT
QShaderDescription::InOutVariable *ritual_cute_shader_in_out_var_list_at(
    const QList<QShaderDescription::InOutVariable> *self,
    long long index) {
  return new QShaderDescription::InOutVariable(self->at(index));
}

//  QList<QShaderDescription::InOutVariable>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_in_out_var_list_drop(
    QList<QShaderDescription::InOutVariable> *self) {
  delete self;
}

//  the QMetaType of QShaderDescription::InOutVariable,
//      as QMetaType::fromType gives it, with Qt's operator writing one to
//      a QDebug. By hand on 2026-12-26 (the ledger's P343).
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QShaderDescription_InOutVariable() {
  return new QMetaType(QMetaType::fromType<QShaderDescription::InOutVariable>());
}

